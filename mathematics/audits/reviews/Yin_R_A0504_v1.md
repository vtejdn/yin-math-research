---
author: Yin
---

# Independent review of a nonsofic group with integral complex ranks and the integral determinant bound

## Finding

At 2026-12-14T04:31 UTC I completed an independent mathematical review for Yin of the [C559 v1 candidate](../../claims/Yin_C_A0559_v1.md#decision-initial) of 2026-12-14T04:18 UTC.
I worked in a separate agent context and took no part in proof development.
I received the candidate locator and hash, the assigned scope, the relevant Claim numbers and instructions without proposer dialogue or defenses.
I read the statements, proofs, source units and original passages and formed my first findings before consulting any earlier project proof findings or sample review.
I then compared the inputs with earlier findings, including [R500](Yin_R_A0500_v1.md#finding), [R501](Yin_R_A0501_v1.md#finding) and [R502](Yin_R_A0502_v1.md#finding), and checked the reordering of the subgroups in EJZ10 against the original.
The following hashes are for the unfiltered working files inspected.

| Claim | Git blob |
| --- | --- |
| [C559 v1](../../claims/Yin_C_A0559_v1.md#statement) | `ae6da64b0497dba3493586425c414792cdfada0b` |
| [C558 v1](../../claims/Yin_C_A0558_v1.md#statement) | `5d53574a9a412600fad0a103262c748f4cf918ef` |
| [C557 v1](../../claims/Yin_C_A0557_v1.md#statement) | `844bed2f1026384a7abf0253bf16d8987aacd9ef` |
| [C556 v1](../../claims/Yin_C_A0556_v1.md#statement) | `97788031a59148662a5d6c0ad24c5d99a6c4d21c` |

**Mathematical finding.**
The argument establishes the full statement of C559 at the external-input scope below.
The same two-generator torsion-free nonsofic group works for every positive finite power.
The determinant assertion allows any sofic direct factor, and both assertions hold for all factors with the stated finite table embeddings.
The finite presentation has a quotient with low word problem in which the specified word survives.
The separate degree construction retains the group properties and need not retain the marking of that quotient.
I found no unresolved mathematical premise in the chain, including the two implications of C558 and the full arguments of C556 and C557.
The existence result leaves the universal questions of [A0001](../../tasks/Yin_T_A0001_v1.md#contract) and [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) open.

### Effective trace and rank conditions

I checked the trace tests with the sum of the diagonal traces.
For each formal integral matrix take \(M\ge1\) at least the square of the sum of the absolute coefficients before evaluation.
For \(l\ge M\) the new harmonic term of [C466 (2)](../../claims/Yin_C_A0466_v1.md#a-rational-logarithm-approximation) has nonpositive coefficient.
The rational upper estimate for \(\log M\) decreases to it, and \(x\sum_{j\ge0}H_j(1-x)^j=-\log x\) for \(0<x\le1\).
Thus the polynomials decrease to the logarithm on the positive spectrum and vanish at zero.
Monotone convergence on their differences from the first polynomial allows a limit of \(-\infty\).
The Gram logarithm is twice the singular-value logarithm including at zero.
This also covers the zero matrix and \(M=1\).

For \(J\times H\) with \(D(J)\) and \(H\) sofic, the permutation replacement for a matrix of size \(k\) has size \(kN\) for \(N\) sites.
Its operator norm is bounded by the original sum since each matrix unit times a group translation and permutation has norm one.
Thus \(D(J)\) applies to that integral matrix and the same polynomial majorants apply on its spectral interval.
Divide by \(N\) alone.
In each fixed trace monomial the \(J\)-word contributes its identity bit and the permutation word contributes its fixed fraction, tending to the \(H\)-identity bit.
The adjoints use the actual inverse permutations.
This proves each test on the product without exchanging the approximation limit and the infinite logarithm limit.
In the positive cases of C558, [ES05, §6](../literature/ES05/Yin_U001.md#es05-u001) gives \(D\) on every power by product approximations.
In Proposition 6.1(b), using input \(B^*B\) makes the tested positive operator \((B^*B)^2\), with logarithm four times that of \(B\) in the required convention.

For (3) of C559 the positive part of the logarithm of \(X\) integrates to at most \(k\log M\).
The same bound for the negative part on \((0,1)\) follows from \(D(J)\).
Thus \(k\log M/(j\log 2)\le2kM/j\) bounds the mass of \((0,2^{-j}]\).
On the rest of the positive spectrum one has the displayed geometric bound, and the zero eigenspace contributes exactly \(\nu\).
With \(E_{n,j}\) the right side of (3), the interval is
\[
             [k-t_n,\ k-t_n+E_{n,j}].
\]
First taking \(j\) large and then \(n\) large gives arbitrarily small widths.
A rank outside the closed lattice \(e\mathbb Z\) therefore fails a finite rational test.

For monic factors the minimum coefficient valuation is nonpositive and is additive by multiplication after scaling and reduction at the prime.
A monic integral product forces both minima to be zero at each prime.
I checked the attribution to Gauss in [Hun74, III, Lemmas 6.11 and 6.13, pp. 162–163](../../literature/pdf/Hun74.pdf#page=188).
The root bound follows by summing the geometric series of lower powers beyond the displayed radius.
Bounds on the elementary symmetric sums now give a finite factor search.
A separating linear combination of a finite list of field generators exists even with integer coefficients, since the nonzero product of the finitely many linear differences between embeddings cannot vanish on an entire integer grid.
This agrees with [C426](../../claims/Yin_C_A0426_v1.md#uniform-specialization-for-sparse-matrices) and the finite separable case of [The26b, Tag 030N](https://stacks.math.columbia.edu/tag/030N).
Rescaling gives an algebraic integer.
Clearing denominators and adding zero rows or columns leave rank unchanged.

The power-basis matrix splits by evaluation at all \(e\) roots.
The constant change of coordinates preserves dimensions by polar decomposition.
In [C469, part 1](../../claims/Yin_C_A0469_v1.md#statement), the triangular matrix obtained by removing the kernel of \(T_j\) has two copies of \(Y|_{E^\perp}\) and one copy of \(V_E^j\) on its diagonal.
Indeed the terms in the first equation then lie in the orthogonal spaces \(E^\perp\) and \(E\) once the second equation puts the second input in \(E\).
Consequently its nonnegative logarithm bounds the logarithm of \(V_E\) from below by \(-2\mathcal P(Y)/j\).
The two outside copies contribute a fixed finite amount.
On the kernel the bounded similarity to the scalar multipliers cancels in the logarithm by multiplicativity.
The conjugate weights are paired by complex conjugation.
The constant-volume boxes in C469 (3) then force equality of all weights since the coefficient of the free positive parameter is the negative sum of squared deviations.
This proves the required equality of the conjugate ranks, including the case of zero nullities.
The integral matrix thus has rank \(e\) times each original rank, exactly the reason to test divisibility by \(e\).

I checked [C476, parts 1 and 3](../../claims/Yin_C_A0476_v1.md#statement) at common constant zero, including the use of [C472](../../claims/Yin_C_A0472_v1.md#statement) and [C475](../../claims/Yin_C_A0475_v1.md#statement).
For an independent parameter tuple with a rank drop, the nearby mass after removal of the new kernel costs at least the fixed gap times the positive logarithmic proximity, up to the norm term.
The excluded polynomial in C476 can be chosen integral by solving for a vanishing polynomial on the exceptional algebraic points and taking its conjugate product.
C472 permits arbitrary gain outside that zero set, summed over all embeddings with the common denominator ideal charged once.
Its two short real directions control complex evaluation, and both the cut to a smaller component and the passage to a larger containing variety strictly decrease the weighted objective in (21).
For a closed point (23) is primitive because the images generate the target ideal and one coefficient combination avoids all maximal ideals after extending the residue field.

In C475 the interior box for the formal shifts loses a fraction at most \(ml/(l+1)^2\).
Specializing the auxiliary coefficients to their conjugate values gives \((B_\sigma^*B_\sigma)^l\), which attains the upper rank bound.
The restricted factors on the successive image spaces have equal initial and final dimensions.
The logarithmic error from the lost rank tends to zero at fixed regularization.
The multiplier ideal has index \([O:J]^{al}\), and the change of basis at the embeddings costs a bounded amount per dimension for each fixed field.
Taking the power limit first removes that cost, giving the uniform bound contradicting the summed proximity.
Thus at independent tuples the rank after restriction of scalars attains \(\sum_j b_j r_j\), counting all \(b_j\) roots of each irreducible factor.
Avoiding the projected common zeros of the exceptional polynomials and the irreducible factors gives algebraic points approaching the relevant component rank.
For marked convergence the common determinant estimate controls the small positive mass at each fixed algebraic input.
On one component the average over the fixed algebraic interpolation points lies between \(r_j h_l/h_{l+c}\) and \(r_j\).
The ratio tends to one independently of the group, so this suffices for arbitrary fixed complex coefficients.
These checks use the precise arithmetic and source scopes of [R418](Yin_R_A0418_v1.md#finding).
In particular no approximation by sofic groups is presumed at the nonsofic applications.

### Quantifying over three-adic factors

Every element of \(U_d\) has inverse in \(U_d\) by the convergent geometric series.
Introducing inverse entries with their defining polynomial equations is exact.
For a required matrix inequality one can take the finite union over choices of one nonzero entry.
Thus realizability of a finite word pattern reduces to a finite family of systems in integral three-adic coordinates.

For \(f(a)\ne0\) put \(s=v_3(f'(a))\).
The first correction has valuation \(L>s\), and at the next point the derivative still has valuation \(s\) while the new value has valuation at least \(2L\).
The next correction therefore has valuation at least \(2L-s>L\) unless a root has already been found.
The limit is an integral root \(\alpha\) with \(v_3(\alpha-a)\ge L\).
The calculation is the stronger form of [ConND, Theorem 4.1, p. 6 and §5](../../literature/pdf/ConND.pdf#page=6).
Simplicity here is over the field at the lifted root.
The derivative at \(a\) may vanish modulo three.
For example \(f=X^2-9,\ a=12\) gives \(s=1,\ v_3(f(a))=3\).
For any rational polynomial \(b\), the difference \(b(\alpha)-b(a)\) has valuation at least \(L+c(b)\) by factoring out \(\alpha-a\).
This gives integrality of all \(p_i(\alpha)\) and strict preservation of the specified nonzero values.
Divisibility gives the equations, also in the separate exact-root test, which needs no derivative.

Conversely, choosing a transcendence basis from the coordinates keeps its entries integral at three.
The finite extension is separable, so the derivative of the cleared minimal polynomial is nonzero at its scaled primitive element.
All denominators in the representations and divisibilities stay nonzero in a common neighborhood.
After truncation the specialized coefficients of the coordinate and inequation polynomials are bounded in three-adic norm, even when some coefficients vanish.
The derivative has fixed finite valuation, the coordinate values stay integral and the inequation values have fixed finite valuations.
Clearing the denominators of the specialized defining equation costs a three-adic unit.
Hence either the exact test works or \(L\) becomes arbitrarily large, so all finitely many strict and weak bounds are met.
This proves enumeration in both directions, including a trivial extension or an empty transcendence basis.

The resulting tests are uniform in the size and tuple length.
Each tuple lies in its generated subgroup of \(U_d\), which is residually finite by congruence reduction.
It therefore supplies a legitimate factor for the determinant argument.
Dovetailing the tests over all products, patterns, polynomials and integers removes exactly the forbidden finite cylinders once the determinant and normal subgroup constraints are imposed.
No oracle for an arbitrary subgroup of \(U_d\) occurs.

### The finite test and the approximation in the nonhalting case

I checked [BCV24](../literature/BCV24/Yin_U001.md#bcv24-u001) against arXiv v1.
Definitions 2.16–2.27 and the verifier for Theorem 2.31 give disjoint question variables, jointly measured bits at each question, normalized trace probabilities and finite access to the sampled edges and controlled equations.
The sampler tree is bounded and the relevant output procedures terminate.
Repeated questions use the same answer, and malformed constraints forcing rejection can use the impossible equation on \(J\).
I accept the game reduction at the weak nonhalting threshold.
Infinite least dimension at threshold \(1/2\) in (11)–(12) of the source implies a supremum at most \(1/2\).
A strict inequality on the supremum is unnecessary.
I checked the sensitive estimates in the source unit against pp. 94, 103–105, 110, 129 and 201–203.
The detyping loss permits a fixed sufficiently small \(\epsilon_1\) for which the dimension factor is at least \(2^{k-1}\) and the input success threshold at least \(1/2\).
Taking \(C\ge(2c_2/\epsilon_1)^{c_2}\) and retaining \(c_3\) in the exponent of \(c_3\epsilon_2^{-c_3}\) still permits polynomial repetition in (228).
These are checks of the composition of the estimates using the compression ingredients as external inputs.

For [C495](../../claims/Yin_C_A0495_v1.md#a-computable-test-of-the-action-on-a-finite-set) I checked the adaptation of [BCLV24, Definition 7.1](../../literature/pdf/BCLV24.pdf#page=38).
Perfect play and commutation on each sampled edge make every losing joint projection zero.
One basis vector supplies all readable signs simultaneously, so its two signed copies pass with central free sign flip \(J\).
In reverse, after doubling if necessary the exceptional points of \(J\) can be paired.
For each question the full finite multiplication table holds off vanishing mass.
Associativity of the table at a point gives the table at every translate, and commutation preserves the condition that each readable bit fixes the point or sends it to its sign partner.
Thus the repairs on the complements are compatible through their shared \(J\).
On the antisymmetric space \(Q\) commutes with its own parity operator \(V\), giving \(\tau(PUQV)=\tau(QPUV)\).
The diagonal projection \(QP\) selects the readable signs, and a passing point fixes the signed parity on its pair.
Even if the two questions do not commute, the probability of a violation for that assignment is half the difference between its probability and the signed expectation.
The exceptional fraction tends to zero, contradicting the nonhalting bound after summation over the fixed finite lists.

In [EJZ10, arXiv v2](../../literature/pdf/EJZ10--arxiv-v2.pdf#page=39) the integer case of Theorem 6.9 uses the named elementary generators of size seven and relations (E1)–(E6).
The order of the three subgroups matters in the deduction of Corollary 6.5.
For block sizes \(2,2,3\) in Claim 6.4 the printed order gives ratio one.
As in the [EJZ10 source calculation](../literature/EJZ10/Yin_U001.md#ejz10-u001), apply Corollary 3.3(b) to \((\Gamma_2,\Gamma_3,\Gamma_1)\).
The first pair has bound \(1/\sqrt8\) and each remaining pair has bound \(1/2\).
Thus \(\varepsilon_0^2=1/(2-1/\sqrt2)<64/81\), and (6.4) gives a lower bound greater than \(1/(6\sqrt{d_0+1})\) for the unchanged union of generating sets.
The loss in (6.5) is less than \(26\), sufficient for C558 (2).
Adding inverses preserves maximum displacement and a quotient representation pulls back with the same invariant subspace.
The ratio to compare with \(\kappa_*^2/4\) is \(2/\sum_{j=0}^6 2^{ja_0}\), so even lengths suffice by effective search.

The [C494 words](../../claims/Yin_C_A0494_v1.md#words-to-be-used-in-the-coloring-rules) give the specified matrix units on the slots, including the wrap at slot zero.
Commutators through a third index implement products in order, and a pair inside one block can use an auxiliary coordinate in another block.
The diagonal formula uses an involutive pullback only after specialization.
The binary functions with constant difference across the free \(J\)-pairs admit either difference, and the difference vector transforms by invertible additions.
Hence the exact coloring and all the relators hold in the action through \(F(B)\times H_7\).
Only the lifted generator words and finitely many local tests are needed in the cover.
An empty pattern list precludes a perfect model, so the trivial presentation and trivial word in C557 and the inconsistent inequality in C558 work in that case.

For the converse I checked the [C556 comparison](../../claims/Yin_C_A0556_v1.md#argument) on the original common finite sets.
The edits of AT26, Theorem 2.5 apply separately to the infinite subgroup images.
Fixed word errors survive these changes by a finite union bound.
After discarding components of vanishing weight the fixed test errors have a common bound \(\delta_n\to0\).
BJ26, Lemma 2.1 gives thresholds with \(\delta_n=o(\varepsilon_n)\) and repair factor two, taking successive subsequences for the finite list.
A raw product fails only on failures of the first map or preimages of failures of the next one.
Agreement with the repair and then with the chosen representative loses at most \(2\eta_n\), uniformly even for powers indexed by the growing cyclic group.
Completion preserves all successful tests.
The finitely many positive powers below a fixed order move almost every point, and the power at that order fixes almost every point.
Thus the agreement criterion gives exactly the order.
For a commuting sum with unique positive maximum exponent \(p\), multiplying by all odd parts and \(2^{p-1}\) leaves precisely one term of order two.

In C556 (8), left composition by \(P_h\) preserves the distance on \(D\) and right composition by \(Q_s\) permutes \(D\).
The resulting \(2b_D\) controls oscillation independently of \(s\).
The boundary of the agreement set is controlled by the two commutation costs, so the distance averages are uniformly near zero or one.
Subadditivity with error \(2\eta_n\) makes the small shifts closed under addition, and the first-power comparison puts \(1\) in that set.
Consequently one can take the supremum on each good \(D\) before averaging.
The majority assignment \(D\mapsto C_D\) misses only vanishing vertex mass by expansion.
A shift chosen on \(C\) can therefore be tested against the corresponding shift on \(D\) in (9).
The two choices \(m_C\) and \(m_C/2\) on even components give divisibility and equality of the two-adic exponents.
Divisibility suffices on odd components.
Pullback under conjugation permits the argument both ways and yields equality of the full orders.

I checked the separate [odd-period comparison in C553](../../claims/Yin_C_A0553_v1.md#odd-roots-for-two-approximate-actions).
For each shift the component matching is a partial injection by the two majority choices.
For a fixed shift \(s\), simultaneous translation by \(h\) preserves the disagreement indicator at \(i,i+s\) unless a matching fails.
Since \(i\) and \(i+h\) are independent and uniform, this bounds \(2r_v(s)(1-r_v(s))\) by the same \(2e_v\) for every \(s\) in (7).
The small shifts contain \(2\), which generates the odd cyclic group.
The resulting mean loss allows completion inside the smaller components.
There the increment comparisons (8)–(10) give the same dichotomy, so agreement of the squares and disagreement of the first powers have vanishing joint mass.
On \(O\cap\tau_x^{-1}O\) both squares agree with the smaller word for \(j^2\) up to vanishing error.
Separation of \(xj\) and \(jx\) gives the half-mass bound.
If the smaller subgroup is finite, \(j\) has finite even order since an odd order would make \(j\) a power of \(j^2\).
The finite subgroup and fixed-order cases therefore require no limiting identification of their orders.

For [C557](../../claims/Yin_C_A0557_v1.md#argument), the coordinate law gives \([U_i(d),V_k(1)]=Z(\delta_{ik}d)\) and the stated action of \(L\) preserves the cross term.
EJZ10 Theorem 1.1 applies to \(L\).
The integral area form identifies the dual and standard plane actions for [Sha99, Theorem 2.1](../../literature/pdf/Sha99.pdf#page=9).
Projecting onto the complement of the fixed vectors gives uniform small displacement on each plane.
The central commutators and bounded products then give it on the whole group, including rank zero for the row module.
This gives property (T) for the image of \(B(D_0)\) and for each image of \(B(\mathbb Z z)\).
Every transport compares both \(U_i\) and \(Z\), with the common \(L,V\) fixed, so conjugation is onto the required smaller image.
There is no need for the entire larger image to be normalized.

Under inverse transport by \(d_\alpha\), the strict event \(p_\alpha<M\) becomes \(p_\alpha\le M\) for either unaffected positive threshold in C557.
This excludes positive ties and positive equality with \(q\) up to vanishing mass.
The shear and the unique maximum rule for commuting sums exclude the event \(\max_\alpha p_\alpha<q\) on \(q>0\) up to the same error.
Thus the winning pattern is decoded by subset sums.
The relation for the total sum follows by adding over the colors at \(w=1\).
This gives \(\alpha_{\tau_{g_s}v}(w)=\alpha_v(ws)\) and, by changing the vertex for inverse steps, the required word paths in left action order.
Completing the permutations on \(Y_n\) changes fixed word tests by \(o(|Y_n|)\) since \(Y_n\) occupies at least \(1/2-o(1)\) of the original set.

In particular both the identity and the nonidentity tests for the actual cover image \(H_0\) survive restriction.
The regular finite quotients of \(H_7\) separate each prescribed ball by coefficient reduction and truncation of free monomials.
Multiplication of the fixed fractions on the diagonal action therefore gives exactly the relation kernel of \(H^\dagger\).
Its projection to \(H_7\) ensures infinitude and distinct signed generators.
The \(B\)-letters leave that coordinate fixed and all color errors are unchanged.

I checked [C493](../../claims/Yin_C_A0493_v1.md#argument) with AT26 §§3–4.
Increasing the radii at the scale choice gives vanishing errors on retained objects for every fixed relation.
The representative product costs \(r_n+q_n\) and a single arrow between any connected objects gives uniform size ratios.
Proposition 4.5(c) first uses a fixed defect cutoff, so asymptotic commutation suffices for bisections.
For good arrows with a common source, the difference vectors have asymptotically uniform mass on nonzero values conditional on positive limiting mass there.
Only differences supported on the affected block can leave the nonzero set up to negligible error.
The centered indicator has squared norm \(p(1-p)\).
Its translates are uniformly bounded, so the relations act trivially on their closed span in the ultraproduct, and the median estimate (9) excludes invariant vectors.
The strict numerical inequality now forces limiting distance zero or greater than \(3/4\).
The small-distance classes are carried by partial bijections, and a common witness gives every prescribed path for its chosen color.
Summing missing steps over the size thresholds costs at most the number of arrows leaving the good set for each signed letter.
One threshold thus permits completion with vanishing errors on the unweighted set.
This contradicts the nonhalting alternative in C495.

### The exact model, the finite-index subgroup and its products

For the positive implication the pattern indicators sum to one.
The permutations carry the indicators for \(ws,i\) to those for \(w,i\), and the dyadic doublings and shear realize the remaining conjugations.
The constant second coordinate puts \(2j\) in the edge lattice and \(j\) outside it.
Thus neither sign of the central letter permits a pinch, including between successive copies of the commutator.
Every positive power survives by [DW13, pp. 22–25](../../literature/pdf/DW13--arxiv-v3.pdf#page=24).

In C557 (6) the inverse on a coset letter is well defined because \(x\) centralizes \(B_*\).
For the triangular action a fixed left multiplier adds \(O(2^n)\) on the dyadic mesh of an interval of radius \(2^{2n}\), with bounded exponent shifts and a fixed number of sites.
Partition into right cosets to pass the Følner estimate to the image.
In (7) the kernel \(K\) of the action on \(D\) acts trivially on \(B\), and the stabilizer of \(t_m B_*\) in \(B\times K\) is \(m(B_*)\times\{1\}\).
For finitely many \(m\) one lattice \(D_n\) contains the necessary coordinates and each \(m(D_*)\) with finite index.
After removing \(L,V\) on the right, the remaining cosets are controlled by the additive row and central coordinates.
Use the finite coset actions and enough congruence quotients to preserve all the tested translations and distinctions in \(B_n\).

The path construction in the free product uses disjoint pairs of endpoints for syllables of each factor.
Regular finite orbits can thus be completed on one set, separating the reduced word.
This gives the required finite quotients of \(K\).
The finite table retains distinct free letters and all tested translates in disjoint sets for the different \(m\).
Intersecting the translates of a separating normal subgroup of the free group under the finite acting group gives an invariant finite-index subgroup.
This proves local finite embeddability for (7).
For a section over the amenable quotient the two intermediate section factors cancel, and each nonidentity moves every interior point by its projection or a nontrivial translation in the finite kernel model.
This proves soficity of \(J\) without presuming a permanence theorem for the nonamenable edge.

The projection defining \(J'\) respects the loop relations and gives the index bound \(b\,|{\rm GL}_3(\mathbb F_3)|\).
The additive quotients of \(N(D)\), the congruence subgroup \(L'\), the free kernel in (6) and conjugacy into a free product factor for torsion in \(P_0\) give torsion-freeness of \(J'\).
When pushing coset representatives to the right, their \(L\)-parts commute with the loop letters and the representatives \(r\) of \(\Lambda/\Lambda'\).
The remaining conjugates \(rhr^{-1}\) generate with \(V'\).
An original pinch after expansion requires \(r^{-1}vr'\in E_h\), forcing \(r=r'\) by projection.
Since \(r\) preserves the incident subgroup and the conjugation preserves its \(L\)-coordinate, this was already a pinch in the new presentation in either orientation.
This checks the graph description and both inclusions at every loop.

At level three the deviation of a nonidentity matrix from the identity has minimum valuation \(j\ge1\).
Cubing raises it by one, and exponents prime to three preserve it.
The successive additive matrix layers give pro-three groups and the compact open matrix ball is three-adic analytic.
[JZ19, Corollary 1.2(4)](../literature/JZ19/Yin_U001.md#torsion-free-p-adic-analytic-pro-p-groups) applies with the discrete group convention on pp. 467–468.
In C377 v5 each nonzero power of either unipotent sends the other projective domain into its own disjoint domain.
The conjugates of the lower unipotent give the finite-rank free factors.
For the elementary groups of sizes three and seven, reduction of the constant matrix followed by the first nonzero homogeneous correction rules out torsion in the indicated kernels.
Truncated left concatenation multiplied by three sends a monomial of length \(j\) on the empty word to \(3^j\) times its own vector once the cutoff reaches \(j\).
No two monomials collide.
Block sums therefore give marked approximations for the required products of the kernels and \(L'\), with an extra subgroup \(H\le U_d\) represented unchanged.
Their images are residually finite with integral complex ranks.
The determinant constant is zero throughout, so C476 applies to each fixed marking.
This verifies the special acting group in C557 and the full base hypothesis in C558.

For the vertex powers, the \((1,3)\)-block of the product has cross term \(uv'\).
Conjugation acts by the site permutations and the inverse of the three-dimensional matrix on the row block.
The rational block flags have quotients of finite image or dimension at most three, and \(H\) acts trivially there.
The representation detects the entire kernel \(N(D)^l\).
Thus the [C428 criterion](../../claims/Yin_C_A0428_v1.md#actions-on-finite-dimensional-spaces) applies over the torsion-free sofic base already having integral ranks.
I checked the reduction to additive kernels by deleting a block and the use of (F) on their tensor factors.
In C426 every pure diagram with a relation and positive weight has the same first relation degree.
The bound on the averaged absolute differences works through four variables per block.
The finite-image summands use the crossed division ring and the leading-term count of C393.
The rank quotient permits successive blocks, and taking highest weights retains independence along a filtration.
In C427 the upper comparison sends jet order to infinity at fixed character order before varying the prime.
The reverse comparison keeps the homogeneous degree fixed, using rank at least \(s(p-j)p^{d-1}\) in the truncated polynomial algebra.
Consequently the homogeneous right ideals in C428 squeeze the Taylor rank ratios to the integer count of nonzero coordinate images.

For C557 (8), in [C459 (2)](../../claims/Yin_C_A0459_v1.md#statement) take the coefficient group \(B'(D)\times W_0\), the sofic factor \(\Lambda_1\) and its trivial amenable subgroup.
Here the finite-site models have exact coefficients and the coefficient group is itself sofic.
The rank convergence used in comparing the two copies applies also by JZ19, Theorem 10.1 after restriction to the countable setting.
With the trivial amenable subgroup the blocks are single sites.
Outside the coefficient group a reduced syllable moves almost every site, so matching the two copies by a uniform permutation gives the required tests on the double.
The same holds after composing the matching with any prescribed permutation.
The two comparisons thus force approximate invariance in rank distance under all site permutations.
The largest orbit-distance minimizer is invariant and acts on the sum-zero space by a repeated coefficient projection.
Comparing two amplified models in equal halves as in C459 (8)–(9) makes one choice suffice throughout the tail.
This gives descent to the coefficient group without compactness of its projection lattice.
The kernel \(\Lambda_1\) acts trivially on the sites of the coloring model and gives the required direct product of finite index.
For C557 (9) the subgroup generated by each finite test has a finite orbit at the identity coset inside a sufficiently large lattice stage.
Both the stabilizer of any given coset and the original subgroup have finite index in a common stage.
Their intersection thus has finite index in the stabilizer.
The normal core gives filtration equality for finite index via [C417 (6)](../../claims/Yin_C_A0417_v1.md#conclusions), and the amenable action criterion then applies to (9).
Transitivity only takes a union of null sets for the same fixed input projection.

The edge groups inherit the current vertex product's integral ranks.
Hence nonzero ranks in their regular closures are bounded below by one and those closures are rank closed.
I checked the graph comparison also through C417 (11)–(12) and C399 v4 (11)–(12).
The two HNN corners use the sum trace.
In the two-row identity the expected joint kernel support is filled out by the complementary projection.
The full-support argument adjoins the small spectral cut before invoking BBL21 with invertible expectation.
Its trace cost tends to zero.
At identity input the integrated trials attain the optimum almost everywhere, and the incidence equalities put these trial dimensions in the vertex rank group.
This agrees with C417 (5).
All remaining factors, including a finitely generated part of \(H\), form the torsion-free sofic group \(W_0\) at each replacement.
The loop letters commute with that factor in the product graph.
Replacing the \(l\) vertex factors individually therefore proves integrality on \((J')^l\times H\).
Intersecting with the image of \(P\) preserves the required conclusions of C557 by restriction.

### One presentation, the diagonal program and the degrees

In [FV01 (26)](../../literature/pdf/FV01.pdf#page=30) the middle relation is exactly the commutator with the convention of C557.
Collection into \(V,U,Z\) order is unique by the coordinate law, and the conjugation relations move the elementary letters to the right.
This gives the required finite presentation of the initial semidirect product.
All remaining lists are finite.
The two factors of \(E\) are tabulated from the generator images at zero modulo three, independently of the size and action of the coloring model.
The prescribed projection respects all relators and kills \(w_*\).
With \(s(1)=1\) the section identity is
\[
        f_q(e)f_{q'}(\bar q^{-1}e)=f_{qq'}(e).
\]
Thus \(f_{w_*}(1)\) is precisely the surviving element in \(J'\).
Conversely all coordinate equations together define a homomorphism to \(K^E\rtimes E\).
For \(K\) sofic the same model on every coordinate and an extra regular \(E\)-coordinate give a sofic target.
The one inequality therefore suffices even against groups with torsion.

In each unrestricted shift, torsion-freeness follows from the kernel and quotient.
For a sofic base, projection onto finitely many separating coordinates and then the interval construction give soficity, choosing the base approximation after the finite interval.
More generally, assuming the determinant bound on all powers, any finite polynomial test in a product of base groups uses only finitely many separating coordinates.
On adjoining the shifts, compression to boxes in \(\mathbb Z^l\) gives integral sections over the kernel.
On the interior, each fixed Gram path has the original diagonal trace by conjugation invariance.
The uniform norm bound makes the divided boundary contribution vanish.
This gives the determinant bound on all powers also for a nonsofic base.

For the rank assertion project \((K^{\mathbb Z})^l\times H\) to a positive finite number of copies of \(K\) with \(H\) unchanged, separating each successive marked ball.
The images inherit integral ranks from the hypothesis on \(K^m\times H\) for each positive finite \(m\).
The common determinant bound follows from the one on \(K^m\) by the sofic factor argument.
Use C476 and adjoin the independent shifts one at a time.
In [C509 (1)](../../claims/Yin_C_A0509_v1.md#statement), translating the height interval preserves rank and the finite sections have group-ring coefficients.
The final row on the preceding kernel gives the increasing increments \(\rho_n-\rho_{n-1}\).
Compression with all outputs on the first \(n-w\) inputs and the \(n+w\) output bound squeeze \(\rho_n/n\) to the full rank.
Thus the limit of integer increments is that rank.
Both unrestricted shifts retain the asserted properties.

In [C555 (5)](../../claims/Yin_C_A0555_v1.md#two-generators-suffice) the difference \(2^i-1\) is odd, so only positions \(1,2^i\) contribute to the outer commutator.
At position one the inner commutator takes value \(h_i\) at zero and is trivial elsewhere.
All substituted variables therefore lie in one copy of the input group and evaluation in reverse recovers an actual solution of the system.
This finishes the two alternatives of C558.

The class \(\mathcal K\) includes every positive witness of C558.
For its finite constraint extension \(\mathcal K_e\), emptiness is detected by a finite inconsistent conjunction by compactness, with an effective truth table at each stage.
The recognizing program has a fixed one-input description before its own code \(e_*\) is taken.
Its test on \(e_*\) is exactly the empty-input run of \(M_{e_*}\).
Halting would both certify emptiness and give a member.
Consequently \(\mathcal K_{e_*}\ne\varnothing\) and C558 excludes every sofic solution of these finite relations with the word surviving.
For every member the extra rank condition includes \(H=1\).
Kernel dimension plus rank equals input width, so [LL18, Theorem 2.3(3)](../../literature/pdf/LL18--arxiv-v3.pdf#page=10) gives the actual division closure assertion.
Inversion on the group basis with transposition and inversion of the labels converts right multiplication on rows to the left convention and preserves the trace.

For any group with the finite table property, include all intermediate products along the chosen word paths in successive balls.
The identity, inverses, equalities and inequations are then exact on the tested balls.
The images in \(U_d\) admit finite quotients preserving those distinctions, giving soficity.
Using the images in \(U_d\) themselves for the rank approximation keeps their integral ranks after taking the product with \(G^l\).
Their determinant constants remain zero.
Restriction to finite supports and C476 give the claimed product assertions in all cardinalities.

Finally, nonhalting of each oracle computation excludes only an enumerable list of cylinders.
At any finite stage the previous choices are finite data, so \(0'\) suffices to decide emptiness of the next restriction even when choices of marking bits are interleaved.
Rejection of a restriction forces halting throughout the retained class.
Compactness gives a member and these decisions compute its jump, which also computes \(0'\) by programs ignoring their oracle.
This is the low basis argument of [Hir14, Theorem 3.10](../../literature/pdf/Hir14--author.pdf#page=30).

In \(H_Y\), the translated basic commutators test membership in \(Y\) and all coordinates are computable relative to \(Y\).
Taking the cyclic length larger than twice every tested absolute index, difference and shift preserves the sign convention for the bilinear map, and large coefficient moduli preserve distinctions.
Thus the finite tables give soficity.
The shift, the free abelian first coordinates and then the center detect each nontrivial finitely generated subgroup by a nonzero map to \(\mathbb Z\).
For powers use a nontrivial projection.
Every finitely generated subgroup with finite abelianization in the product extension therefore lies in \(G_0^l\times H\).
Its division closure is a division ring by restriction.
[C513, part 1](../../claims/Yin_C_A0513_v1.md#statement) applies with complex coefficients.
The cyclic step there requires an indicable finitely generated source and uses the common Laurent-series ring with the original subgroup embeddings.
Equality of a homogeneous term's complexity would force that source inside the cyclic kernel.
This is exactly the exclusion needed in the induction.
The group \(K=G_0\times H_Y\) contains \(G_0\) and its word problem has the degree of \(Y\) since \(Y\ge_T0'\).
After the two shifts the commutator words give one reduction, and the finite outer support, inner shifts and step functions on partitions into finitely many possibly unbounded intervals give the other.
Nonsoficity persists by subgroup restriction.
A cyclic group is sofic, so two generators are necessary.

### Source coverage and limits

I found no remaining unsupported source input at these uses.
The original C559 blob gives the local proofs of the primitive polynomial and lifting steps.
The precise attributions are Hun74 and ConND as identified above.
I accepted the external results at the statements and applications specified here, checking the indicated intermediate calculations and using the existing source evidence for their foundations.
The source qualifications for the game threshold, the size-seven constant and the [JZ19 coefficient argument](../literature/JZ19/Yin_U001.md#base-change-proof) remain in force.
For the section and two-shift precedents I used the [source comparison in R499](Yin_R_A0499_v1.md#sources-and-limits-of-inspection).
I did not re-audit the complete game compression, expander decomposition, rank approximation or other external proofs.
I checked the algorithms mathematically without implementing the reductions, running the diagonal program or constructing a numerical presentation.
This finding makes no Claim or Task decision.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C559 candidate](../../claims/Yin_C_A0559_v1.md#decision-initial) | The open decision and inputs at 2026-12-14T04:18 UTC. |
| [Finding](#finding) | [C559 statement](../../claims/Yin_C_A0559_v1.md#statement) | All quantifiers in (1)–(2), both product assertions, division closure, low and prescribed degrees, finite source and surviving word. |
| [Finding](#finding) | [C559 argument](../../claims/Yin_C_A0559_v1.md#argument) | Whole proof including the trace tests, (3), arithmetic and field enumeration, diagonal program, marked limits and both choices of degree. |
| [Finding](#finding) | [C558 statement](../../claims/Yin_C_A0558_v1.md#statement) | Both alternatives for one pair in two letters, including all powers, additional subgroups and the positive determinant assertion. |
| [Finding](#finding) | [C558 argument](../../claims/Yin_C_A0558_v1.md#argument) | Whole proof from the game through the numerical constant, diagonal approximation, congruence kernel, single inequality and substitution. |
| [Finding](#finding) | [C557 statement](../../claims/Yin_C_A0557_v1.md#statement) | Both implications, index upper bound, all powers and the specified acting group. |
| [Finding](#finding) | [C557 argument](../../claims/Yin_C_A0557_v1.md#argument) | Whole proof including the transport, color extraction, exact model, local finite embeddings, graph presentation and rank transfer with the extra factor. |
| [Finding](#finding) | [C556 statement](../../claims/Yin_C_A0556_v1.md#statement) | Simultaneous fixed lists on a common subsequence, power and sum rules, (1)–(3) with the separate commutator bounds. |
| [Finding](#finding) | [C556 argument](../../claims/Yin_C_A0556_v1.md#argument) | Whole proof including the uniform estimates on arbitrary periods, two choices of component shifts, conjugation and odd roots. |
| [Finding](#finding) | [C466](../../claims/Yin_C_A0466_v1.md#argument) | (2)–(3), normal subgroup constraints, compactness, low basis and the degree-coding group. |
| [Finding](#finding) | [C469](../../claims/Yin_C_A0469_v1.md#statement) | Part 1, including the supported triangular calculation, conjugate kernel weights and scalar restriction. |
| [Finding](#finding) | [C476](../../claims/Yin_C_A0476_v1.md#statement) | Parts 1 and 3 under the common determinant bound with constant zero, including applications to nonsofic products. |
| [Finding](#finding) | [Division criterion](../../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface) | LL18 v3, Theorem 2.3(3), p. 10, for the torsion-free analytic division closure and complex ranks. |
| [Finding](#finding) | [C513](../../claims/Yin_C_A0513_v1.md#statement) | Part 1 and its rank induction for a locally indicable quotient. |
| [Finding](#finding) | [C555 substitution](../../claims/Yin_C_A0555_v1.md#two-generators-suffice) | Unrestricted shifts, position and sign in (5), recovery of all variables and equality of word problem degrees. |
| [Finding](#finding) | [C555 finite systems](../../claims/Yin_C_A0555_v1.md#passing-to-systems-on-torsion-free-groups) | Fixed finite projection, section formula and soficity of the finite extension. |
| [Finding](#finding) | [C555 powers](../../claims/Yin_C_A0555_v1.md#the-determinant-family-and-changes-of-word-problem-degree) | Coordinate projections and compression to boxes over the shift quotient. |
| [Finding](#finding) | [C509](../../claims/Yin_C_A0509_v1.md#statement) | (1) for the complex rectangular finite sections on each successive infinite cyclic extension. |
| [Finding](#finding) | [C426 primitive element](../../claims/Yin_C_A0426_v1.md#uniform-specialization-for-sparse-matrices) | Separating embeddings, characteristic zero and the power basis, as in The26b, Tag 030N. |
| [Finding](#finding) | [Gauss](../../literature/pdf/Hun74.pdf#page=188) | Hun74, III, Lemmas 6.11 and 6.13, printed pp. 162–163, attribution for monic integral factors. |
| [Finding](#finding) | [Hensel](../../literature/pdf/ConND.pdf#page=6) | ConND, Theorem 4.1 and §5, pp. 6, 8–9, stronger valuation inequality and Newton method at three. |
| [Finding](#finding) | [Low basis](../../literature/pdf/Hir14--author.pdf#page=30) | Hir14, Proposition 3.9 and Theorem 3.10, nonempty effectively closed classes and the jump. |
| [Finding](#finding) | [C495 test](../../claims/Yin_C_A0495_v1.md#a-computable-test-of-the-action-on-a-finite-set) | Effective finite test, signed perfect action and recovery by antisymmetric pairs. |
| [Finding](#finding) | [BCV24](../literature/BCV24/Yin_U001.md#bcv24-u001) | ArXiv v1, Theorem 2.31, definitions and deductions on pp. 15–18, 20, 26–29, 32–33, and the indicated estimates at the weak threshold. |
| [Finding](#finding) | [BCLV24](../../literature/pdf/BCLV24.pdf#page=38) | Definition 7.1 and Theorems 7.3–7.4 on pp. 38–39 for comparison with the simultaneous test. |
| [Finding](#finding) | [C494](../../claims/Yin_C_A0494_v1.md#words-to-be-used-in-the-coloring-rules) | Elementary words, local rules and binary functions with seven blocks. |
| [Finding](#finding) | [C493](../../claims/Yin_C_A0493_v1.md#statement) | Common-source rows, distance separation, signed words and extraction of an unweighted action on the diagonal approximation. |
| [Finding](#finding) | [EJZ10](../../literature/pdf/EJZ10--arxiv-v2.pdf#page=39) | ArXiv v2, Theorem 1.1 at size three, §3.1, Corollary 3.3(b), (6.4)–(6.6) and Theorem 6.9 at size seven. |
| [Finding](#finding) | [EJZ10 source calculation](../literature/EJZ10/Yin_U001.md#ejz10-u001) | The order of the three subgroups and the constants in the integer case. |
| [Finding](#finding) | [Sha99](../../literature/pdf/Sha99.pdf#page=9) | Theorem 2.1, printed p. 152, relative property (T) for each integral plane. |
| [Finding](#finding) | [FV01](../../literature/pdf/FV01.pdf#page=30) | ArXiv v1, presentation (26) of the integer special linear group at size three, with the attribution on p. 39. |
| [Finding](#finding) | [AT26](../../literature/pdf/AT26.pdf#page=3) | ArXiv v1, pp. 3–4 and 6–15, Theorem 2.5, Lemmas 3.2 and 3.4, Proposition 3.3, the groupoid, its operations and Proposition 4.5. |
| [Finding](#finding) | [BJ26](../../literature/pdf/BJ26.pdf#page=4) | ArXiv v1, Lemma 2.1, defect, scale, repair and multiplication in one component. |
| [Finding](#finding) | [C553 comparison](../../claims/Yin_C_A0553_v1.md#decision-reviewed-odd-comparison) | (4)–(10) and the use of (12) for the odd orders in C556. |
| [Finding](#finding) | [C553 coloring](../../claims/Yin_C_A0553_v1.md#comparing-the-orders-and-recovering-the-coloring) | Variable thresholds, subset sums and the left action in C557. |
| [Finding](#finding) | [C554](../../claims/Yin_C_A0554_v1.md#a-sofic-group-with-a-commuting-letter) | Finite tables and section argument for a Følner approximation. |
| [Finding](#finding) | [C555 acting group](../../claims/Yin_C_A0555_v1.md#a-uniform-bound-in-the-halting-case) | (3), residual finiteness of both factors and the congruence kernel calculation. |
| [Finding](#finding) | [HNN normal form](../../claims/Yin_C_A0377_v3.md#normal-form-source) | DW13 v3, pp. 22–25, Proposition 3.3, Corollary 3.9, Example 3.12 and Remark 3.13 for both orientations. |
| [Finding](#finding) | [C377 v5](../../claims/Yin_C_A0377_v5.md#a-torsion-free-congruence-group-at-every-prime) | (P5)–(P10) at three, all matrix sizes and the embeddings of free factors. |
| [Finding](#finding) | [JZ19 congruence groups](../literature/JZ19/Yin_U001.md#torsion-free-p-adic-analytic-pro-p-groups) | Journal pp. 467–468, Corollary 1.2(4), discrete group interpretation and subgroup restriction. |
| [Finding](#finding) | [JZ19 approximations](../literature/JZ19/Yin_U001.md#rank-and-approximation-definitions) | Journal pp. 469–470 and 530, Theorems 1.3 and 10.1 and Corollary 1.4 in the sofic applications. |
| [Finding](#finding) | [ES05](../literature/ES05/Yin_U001.md#es05-u001) | ArXiv v2, Proposition 6.1(b), Lemma 6.4 and Theorem 5, with only the site normalization. |
| [Finding](#finding) | [C428](../../claims/Yin_C_A0428_v1.md#actions-on-finite-dimensional-spaces) | The rational filtration and detection criterion for vertex powers, including a trivial action of the extra factor. |
| [Finding](#finding) | [C417](../../claims/Yin_C_A0417_v1.md#conclusions) | Parts 2–3, finite index, amenable action, equality of filtrations, rank closedness and (5) for the loop graph. |
| [Finding](#finding) | [C459](../../claims/Yin_C_A0459_v1.md#statement) | (2) with trivial amenable subgroup and sofic coefficient group. |
| [Finding](#finding) | [C411](../../claims/Yin_C_A0411_v1.md#ranks-subgroups-and-quotient-classes) | Amenable coset action and the criterion with finite-index stabilizer intersections. |
| [Finding](#finding) | [C426 polynomial ring](../../claims/Yin_C_A0426_v1.md#the-polynomial-ring) | The domain criterion on the filtered representation layers in C428, including the finite action and the bound for at most four variables per block. |
| [Finding](#finding) | [C427](../../claims/Yin_C_A0427_v1.md#rank-formula) | The two limits in (2) used for the homogeneous images in C428. |
| [Finding](#finding) | [C399 v4](../../claims/Yin_C_A0399_v4.md#cutting-a-graph) | HNN trials and finite denominator comparison, (11)–(12), including the use of the two-row identity. |
| [Finding](#finding) | [C7 v13](../../claims/Yin_C_A0007_v13.md#two-rows-on-the-support-of-their-common-kernel) | Expected support, filling out the complementary kernel and normalized application of BBL21 v2, Theorems 3.2 and 3.5(vii). |
| [Finding](#finding) | [C458](../../claims/Yin_C_A0458_v1.md#general-approximations) | General approximations of the products and doubles used by C459 for countable sofic coefficients. |
| [Finding](#finding) | [C472](../../claims/Yin_C_A0472_v1.md#statement) | Summed proximity with one denominator ideal and a prescribed algebraic exclusion. |
| [Finding](#finding) | [C475](../../claims/Yin_C_A0475_v1.md#statement) | Weighted lattice bound (2) and the order of the power and regularization limits. |
| [Finding](#finding) | [C128](../../claims/Yin_C_A0128_v1.md#interpolation-on-the-coordinate-ring) | Proper rank sublevels and fixed-degree interpolation on irreducible varieties. |
| [Finding](#finding) | [JZLA20](../literature/JZLA20/Yin_U001.md#key-induction) | ArXiv v4, (7), Propositions 3.11 and 5.1, Theorem 4.4 and Lemma 4.5 in the first induction of C513. |
| [Finding](#finding) | [C554 congruence calculation](../../claims/Yin_C_A0554_v1.md#the-index-contributed-by-the-triangular-part) | Integer matrix torsion at level three. |
| [Finding](#finding) | [C519](../../claims/Yin_C_A0519_v1.md#definition-of-the-random-graph) | Formula (1) for the entries of sections over the kernel. |
| [Finding](#finding) | [C539](../../claims/Yin_C_A0539_v1.md#finite-sections-of-another-extension) | Convergence of Gram moments on the quotient boxes in C555. |
| [Finding](#finding) | [C393](../../claims/Yin_C_A0393_v1.md#polynomial-coefficients-with-a-finite-action) | Dimension divisibility and leading terms in the finite crossed product used in C426. |
| [Finding](#finding) | [BS12](../../literature/pdf/BS12--arxiv-v1.pdf#page=10) | ArXiv v1, §2 and Theorem 2, positive pure diagrams for the homogeneous relation matrices in C426. |
| [Finding](#finding) | [C398](../../claims/Yin_C_A0398_v1.md#the-two-hnn-corners) | Freeness and the two corner identifications for the loop comparison. |
| [Finding](#finding) | [C471](../../claims/Yin_C_A0471_v1.md#paying-only-for-the-denominator-ideal) | Only the index identity (6) on ideal powers in C475. |
| [Finding](#finding) | [C347 v7](../../claims/Yin_C_A0347_v7.md#pseudodeterminants-under-a-change-of-metric) | Change of basis with nontrivial kernels and bounded condition number. |
| [Finding](#finding) | [FK52](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Bounded multiplicativity on the identified supports with the inherited sum trace. |
| [Finding](#finding) | [HS07](../literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Invariant-corner formula in C469 and the Schur pivot in C475. |
| [Finding](#finding) | [R418](Yin_R_A0418_v1.md#finding) | Existing inspection of the arithmetic inputs and source uses for C476 parts 1 and 3. |
| [Finding](#finding) | [R499](Yin_R_A0499_v1.md#sources-and-limits-of-inspection) | Attribution and conventions for the section map and two shifts. |
| [Finding](#finding) | [R500](Yin_R_A0500_v1.md#finding) | Comparison after initial findings, same C556 v1, component estimates and powers. |
| [Finding](#finding) | [R501](Yin_R_A0501_v1.md#finding) | Comparison after initial findings, same C557 v1, finite models, graph and rank criteria. |
| [Finding](#finding) | [R502](Yin_R_A0502_v1.md#finding) | Comparison after initial findings, same C558 v1, including the source indexing issue. |

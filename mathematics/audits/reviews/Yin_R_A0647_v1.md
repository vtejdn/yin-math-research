---
author: Yin
---

# Independent review of the hyperlinear nonsofic groups with simultaneous determinant bounds

## Finding

At 2026-12-15T22:30 UTC I found that the [C696 v1 candidate](../../claims/Yin_C_A0696_v1.md#decision-initial) at Git blob `9cb07e7bf08846485f4eb16232a674a1278a4637` establishes the [whole statement](../../claims/Yin_C_A0696_v1.md#statement) and its evaluation consequences.
I reviewed for Yin in an isolated agent context and took no part in development or repair.
I received the fixed input, scope and references to the two contracts without development discussions, author defenses or a proposed verdict.
I formed and reported my initial findings from the argument and its mathematical inputs before consulting the earlier independent findings listed below.
I checked the new constructions and all changed interfaces directly.

For every index the cover and both residual finiteness assertions hold.
The common kernel in (1) is the displayed dyadic torsion group for a nonhalting index and is trivial for a halting index.
The simultaneous determinant bounds include mixed products, repetitions and the stated cyclic wreath products, with the arbitrary sofic factor added last.
The family gives positive instances of [A0007 v4](../../tasks/Yin_T_A0007_v4.md#upgraded-question) outside the sofic class and satisfies the power, evaluation and stable finiteness conditions of [A0008 v2](../../tasks/Yin_T_A0008_v2.md#original-question).
This review assesses neither Task for completion.

### The graph and the word algorithm

C585 gives the same fixed ambient group for all the machines, with distinct nonidentity positions, a computable test and both coloring implications.
Each pruning step preserves every occurring pattern in an exact coloring because translation by \(s\) bijects the two sets of witnesses.
An empty list excludes halting.
For each nonzero residual the surviving first sum supplies a coefficient one outside the positions at the identity.
Replacing that basis vector and then replacing one \(a_\alpha\) by \(a\) gives the required splittings one residual at a time.
This works for a singleton list and requires no independence between residuals.

The column is integral, so the cross term \(uv'\) respects every additive map on rows and center.
The shears and doublings are invertible on the stated modules, with \(j\) used once when \(z=j\).
The full \(Rj\) is fixed on each edge and by \(\Lambda\).
Thus \(Z(Rj)\) is central in the whole extension and embeds by normal form.
In either central quotient the divided subgroup lies in both incidences and is fixed pointwise.
Imposing its relations on the vertex gives precisely the quotient presentation with injective incidences.
Both pinch tests are independent of the lift, and \(Z(j)\) has exact order two modulo \(Z(2\mathbb Zj)\).
A reduced intervening word involving earlier loop types lies outside the vertex group, which justifies successive use of the single-loop normal form.

Inverse doublings generate the dyadic multiples of every \(a_\alpha\) separately in the rows and center.
Subtracting the sum from its shear by \(j\) gives the same multiples of \(j\), and translations generate all sites.
Each pinch contributes at most a fixed number of support positions for the given machine.
Vertex products take unions of translated supports, and the acting entries concatenate without duplication.
In \(O(N+1)\) operations a label gains at most linearly many prefixes of length at most \(N\).
Integral affine matrices and their inverses have linear bit length.
Only fixed pinch maps increase the common dyadic denominator exponent, by a bounded amount per pinch.
Each product uses integer action on dyadic entries, so even allowing linear bit growth in numerators per operation gives quadratic bit length.
Scanning pairs and applying C585 on labels of quadratic length yields a common polynomial exponent with a computable factor from the finite data.
This concerns words after preparation.
Enumerating the words that represent the identity gives a recursive presentation uniformly.

### Finite separation and the trace models

Separating the finitely many support positions jointly with \(1,S\) preserves the indicated basis tests.
A nonzero complementary dyadic coefficient survives every sufficiently large odd modulus, since it suffices to exceed the absolute value of a nonzero numerator.
For any incident summand \(E\) in the finite position module \(D_1\) the two kernel identities are
\[
 E\cap bD_1=bE,\qquad E\cap(bD_1+Rj)=bE+Rj.
\]
The second follows by subtracting the \(Rj\) component inside \(E\).
Both subgroups are invariant in both directions under the edge automorphism.
In (6) the row still has its entire reduction, which maps onto the reduced central module for computing the pairing.
The chosen finite quotient of \(\Lambda\) and a sufficiently large odd modulus for the column and linear coordinates retain the required nonidentity tests there.
Together these checks preserve all prescribed exclusions and distinctions for the two groups, using the second kernel identity only for the center of the quotient by \(Z(Rj)\).

For a finite vertex group, restrict each loop translation to pairs staying in the union of the visited vertex orbits.
The entire source orbit of any such point maps equivariantly onto the target orbit of its image.
The remaining orbits are free and have equal sizes and counts on the two sides.
Their equivariant matching preserves every prescribed forward and reverse step.
The resulting finite quotient can retain the whole finite vertex group, so the cover admits the specified cyclic image of its central line for each sufficiently large odd \(b\).

In the joint finite image for (7), the first factor kills \(C\) and eventually excludes each fixed element off \(C\) from \(C_n\).
The second gives order \(b_n\) on the line.
The section identity gives the representation law and all nonzero matrix entries are \(b_n\)-th roots of unity.
Translation by an element outside \(C_n\) has no fixed coset.
The equal dimensions give the ordinary average over \(k\).
For \(r/2=a/2^d\), the integer \(a(1-b_n)/2^d\) represents the residue for \(n\ge d\).
The correction in each phase is bounded in distance from one by \(2\pi |a|2^n/(2^d b_n)\).
The remaining phases run through complete periods, with mean one for \(r\in2\mathbb Z\) and zero otherwise.

Thus all fixed section defects tend to the identity in normalized Hilbert–Schmidt distance.
The images of the section in a tracial ultraproduct are a representation with the regular trace.
Embedding the matrices unitally in the hyperfinite factor gives the same representation in its tracial ultrapower.
The trace identifies the closed linear span of those unitaries in the associated \(L^2\) space with \(\ell^2(Q(e))\), intertwining left multiplication and giving the normal trace-preserving embedding.
The finite-image representations themselves are on the cover and pull back to the free marking.
At \(r=1\) the odd \(k\)'s give half the singular values of the lifted \(1+\jmath(e)\) at most \(\pi 2^n/b_n\), all positive since \(b_n\) is odd.
The other half are at most two, giving normalized logarithms tending to \(-\infty\).
In the quotient the spectral masses at zero and two are each \(1/2\), giving \((\log 2)/2\) with zero omitted.

### The obstruction and the common kernel

The image of \(B(D_0)\) and the images of the groups \(B(\mathbb Zy)\) are finitely generated Kazhdan groups by C557 and passage to quotients, also for zero rank or finite images.
For each specified transport \(y\mapsto y'\), conjugation maps the image for \(\mathbb Zy\) onto the image for \(\mathbb Zy'\), since the columns and linear generators are fixed and every row and central generator has its prescribed image.
In particular doubling takes the group for \(a_\alpha\) onto the group for \(2a_\alpha\).
C556 compares exponents under each inclusion at the corresponding vertex and transports the order under conjugation between the small groups.
This proves (8) without requiring normalization of the large group.
One subsequence suffices for all the subset sums, translates, doubles, shears and their defining identities.
Detection gives order exactly two for \(Z(j)\), so its exponent is one with probability tending to one.

Under the inverse doubling permutation the event \(p_\alpha<M\) becomes \(p_\alpha\le M\) up to vanishing error for each indicated positive threshold, since the threshold is preserved there.
The two probabilities agree up to vanishing error by uniformity, even when \(M\) varies with the vertex.
This removes every positive tie needed in the proof.
A unique positive maximum survives in the sum, and a sum of elements of odd order in the common center still has odd order.
The shear preserving \(z\) excludes a positive tie with \(a+z\) as well as with \(a\).
A larger exponent for \(z\) would force exactly that tie with \(a+z\).
Starting with \(j\) therefore gives a positive maximum and the remaining tests give (9).

At the translated vertex each residual has exponent smaller than this maximum, including the zero residual with exponent zero.
The partition by colors gives \(sa=a+\sum_i r_{s,w,i}\), hence the same maximum at both vertices by (8).
A subset sum reaches it exactly when the subset contains the maximizing pattern.
Applying this on both sides of the second comparison after (9) yields the required pattern identity.
Using the inverse image for a negative letter and removing rightmost letters keeps all prefixes in the free ball.
The finitely many transported exceptional sets have vanishing total weight.
Restriction to the image of \(H_r\) gives the quotient approximation of C585, even for coincident labels or finite image, and the cross commutations hold up to vanishing Hamming error.
Thus a detecting homomorphism forces halting.

Simultaneously doubling rows and center on the cover respects the bilinear pairing with the unchanged column and commutes with the edge maps.
The inverse halves these coordinates.
The preimage of \(Z(2\mathbb Zj)\) under the \(k\)-fold doubling is \(Z(2^{1-k}\mathbb Zj)\).
Every homomorphism killing \(\jmath(e)\) factors through the induced surjection, so in the nonhalting case the same obstruction applies at each iteration.
The union of the kernels is the whole displayed central quotient, and residual finiteness of \(\bar Q(e)\) gives the reverse containment.

### The exact coloring case

Separating finite positions while retaining the action on \(X\) preserves the normal form tests before any odd reduction.
For the kernel with quotient \(\Lambda_n\), moving representatives right gives generation by the stated vertex and translated loops.
An expanded pinch requires \(c^{-1}vc'\) in the original incident group.
Its projection forces \(c=c'\), after which the condition is precisely the translated incidence in the kernel.
Here \(\Lambda_0\) acts trivially on the finite position module.

With the inverse pullback convention, \(P\) in (10) kills each residual by the exact coloring identity.
The indicators partition the nonempty set \(X\), allowing empty individual supports.
Thus the supported doublings, the shear for \(j\) and identity for the other shears all intertwine on their entire edge modules, including the added \(Rj\).
Conjugation by a site permutation permutes the triangular factors.
Inverting the subgroup Følner sets from C557 gives the required right translations and the sum of the boundary losses for the finite list of paths can be arbitrarily small.

One lattice contains all intermediate entries and both sides of all the tested pinches.
At each state its second image in (12) is finite by bounded denominators on a finite basis.
The row image maps onto the central image by deleting only the first component's \(j\)-coordinate.
Thus reduction of the integral acting entries by a common multiple of the additive exponents preserves the pairing and matrix actions.
Every state fixes \(P(j)\), so the center map descends modulo \(2\mathbb Zj\).
The two kernel identities above apply before intersecting with the lattice, and (11) gives equality of the second components.
This proves equality of the kernels in (13) on the restricted source, with the restricted target its exact image.
No inverse doubling has to preserve the entire lattice.

Among the finitely many tested entries, the first component detects every nonzero row entry and every central entry off \(Rj\) for sufficiently large odd modulus.
A pure central entry \(\lambda j\) survives precisely for \(\lambda\notin2\mathbb Z\) by the constant second coordinate on \(X\).
Every exclusion from an edge is detected either by \(\Lambda_0\) or by a complementary coefficient, which survives even in the reduced center since \(Rj\) lies in every edge.
These tests exclude membership on both restricted sides.

Reading \(tgt^{-1}\) from \(m'\) uses the reverse step to \(m\), then the \(m\)-factor, then the forward step.
Equation (13) gives the required \(m'\)-factor for the pinch, and the other orientation uses its inverse.
This works also for a stationary step.
An indexed inverse pair in a reduced reading could pinch only for an original inverse pair, already excluded by the vertex test.
After fixing the states there are finitely many nontrivial readings, detected together by the finite path argument.
Completing the partial bijections leaves good paths and their reverse steps intact.
On each good starting fiber the identity returns with identity translation, while a nonidentity has no fixed point.
Finite table tests give soficity of the kernel.
The section embedding of C555 uses one common kernel model on the finitely many coordinates and the regular quotient action, with no torsion restriction for this implication.
This proves soficity of \(Q_n\) and hence of \(Q(e)\) by first separating each finite table.

### The simultaneous bounds and the fields

The machine preparation uses codes alone, and a flagged leaf can be detected before starting any word test on its expression.
Products and finite configurations give terminating word tests recursively on every admissible expression.
The rational polynomials of C466 decrease on the entire common Gram interval and vanish at zero.
Monotone convergence on their differences from the initial majorant gives twice the omitted-zero logarithm with the sum trace, even for value \(-\infty\).
A strictly negative trace is a finite rational witness and all expressions, matrices and polynomial indices can be dovetailed.

The code \(e(x,i)\) is formed before choosing \(d\).
If the disjunction held at \(d\), (14) would force every encoded machine to halt, excluding flags and giving exact models for every leaf.
Finite products of permutation models preserve soficity.
In the finite cyclic construction of C587 the site for \(u\) after a top step \(k\) is \(\sigma(u^{-1})\sigma(k)v\), equal to \(\sigma(u^{-1}k)v\) on good tests.
The same tests distinguish finitely many support sites, and a sufficiently large modulus preserves all differences for the infinite cyclic base.
Thus every tested group would be sofic, contradicting rejection by the determinant theorem.
This proves the simultaneous bounds without requiring an algorithm for soficity.
With the disjunction false, (14) and the two coloring implications give (2), and a machine running forever supplies the single example.

For a further sofic factor only the subgroup generated by the matrix labels matters.
Substituting permutation matrices keeps the original coefficient norm bound.
Dividing by the number of sites preserves the original diagonal sum in the limit of each polynomial trace.
Imposing all these bounds after taking the finite polynomial limits proves the product assertion of C559.

For every group in the list before this last product, the list also contains its wreath product with a cyclic group of order prime to any fixed \(p\) and greater than one.
C587 therefore gives both evaluations and equivalence of vanishing for the precise integral pivots invertible modulo \(p\).
It also gives stable finiteness in every positive characteristic.
The candidate's last reference to C587 identifies only this positive-characteristic part of the field assertion.
The corresponding characteristic-zero argument is in [C590, Evaluation at every prime](../../claims/Yin_C_A0590_v1.md#evaluation-at-every-prime).
A failure involves only finitely many coefficients, whose generated field embeds in \(\mathbb C\) by sending a finite transcendence basis to algebraically independent complex numbers and extending algebraically.
The faithful regular representation would then give a failure in a finite matrix von Neumann algebra, where equality of the two support traces makes a one-sided inverse two-sided.
This verifies the all-field conclusion and identifies the additional locator needed for that sentence.

### Source scope and limits

I checked [Thom, pp. 204–206](../../literature/pdf/Tho10.pdf#page=10), including Lemma 3.4, Remark 3.5 and the second proof of Proposition 3.3, and [Burton, §3](../../literature/pdf/Bur26.pdf#page=3) on the finite character models.
The central quotient in Remark 3.5 applies to this residually finite cover, and (7) verifies hyperlinearity directly.
For the countable-group equivalence I checked [Ozawa, arXiv v2, Proposition 7.1, pp. 23–24](../../literature/pdf/Oza04.pdf#page=23) and [Pestov, arXiv v8, Theorem 8.5, p. 20](../../literature/pdf/Pes08.pdf#page=20).
[Rădulescu, arXiv v3, Proposition 2.5, p. 4](../../literature/pdf/Rad08.pdf#page=4) assumes infinite nonidentity conjugacy classes, which the central involution precludes here.

I checked the approximation and component hypotheses of [AT26 v1, pp. 3–4](../../literature/pdf/AT26.pdf#page=3) and [BJ26 v1, Lemma 2.1, p. 4](../../literature/pdf/BJ26.pdf#page=4) for the infinite Kazhdan images in C556.
I accept the decomposition and finite group statements at the scopes of R500.
The coloring theorem retains the game and expansion inputs of R531, including the weak nonhalting bound.
I used the recorded normal-form inspection of [DW13 v3](../../claims/Yin_C_A0377_v3.md#normal-form-source) for both orientations.

I checked [Elek and Szabó, arXiv v2, pp. 16–18](../../literature/pdf/ES05.pdf#page=16) through Theorem 5.
Using \(A=X^*X\) in Proposition 6.1(b) gives the fourth power of \(|X|\) and normalization by the number of sites alone.
The [repeated column condition](../literature/ES05/Yin_U001.md#columns-of-the-finite-approximation) is avoided by the [permutation proof of C451](../../claims/Yin_C_A0451_v1.md#sofic-groups-and-arbitrary-conjugacy-classes).
The positive eigenvalues of each integral Gram matrix have product a positive integer by the characteristic polynomial, including empty product one.
Each fixed polynomial majorant thus has nonnegative normalized trace, and permutation word traces give its regular limit.
This also verifies the theorem's application to singular matrices.

I compared the binding and argument of each cited upstream finding with the corresponding unchanged input.
I recovered the reviewed candidate hashes by restoring the initial decision selections in memory, except for C555 and C559 where I compared the invoked passages directly with the reviewed Git blobs.
The additional field locator above is the only citation qualification I found for the candidate.
I found no unresolved mathematical dependency at this scope.
I did not re-audit the complete external proofs, run the machine construction or assess priority.
The shared dyadic subgroup gives no detecting map by itself for either earlier example of C659, and no finite presentation or general determinant implication follows from this argument.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0696_v1.md#decision-initial) | Open decision of 2026-12-15T22:15 UTC including the selected proof and inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0696_v1.md#statement) | All quantifiers, both kernel cases, complexity, trace models, products, lamps and the uniform family. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0696_v1.md#argument) | Whole proof through (1)–(14), including the altered edge groups, both finite separations, characterization by halting and all interfaces. |
| [Finding](#finding) | [Simultaneous choice](../../claims/Yin_C_A0696_v1.md#a-single-choice-imposing-the-integral-bounds) | Single program, flags and determinant tests, mixed expressions, extra factor, evaluations and all fields. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_A0696_v1.md#scope) | Logarithm divergence, regular trace and limits of the comparison with the earlier groups. |
| [Finding](#finding) | [C585](../../claims/Yin_C_A0585_v1.md#conclusions) | Conclusions 2–3 with the fixed free factor of rank two and the quotient converse as in [R531](Yin_R_A0531_v1.md#finding). |
| [Finding](#finding) | [C576](../../claims/Yin_C_A0576_v1.md#the-group-and-its-marking) | Pruning, basis, normal forms and [order comparisons](../../claims/Yin_C_A0576_v1.md#comparison-of-the-central-orders) as in [R521](Yin_R_A0521_v1.md#finding). |
| [Finding](#finding) | [C557](../../claims/Yin_C_A0557_v1.md#heisenberg-groups-with-several-central-coordinates) | Coordinate functor, property (T) at finite rank and [triangular group](../../claims/Yin_C_A0557_v1.md#soficity-of-the-group-with-the-extra-letter) as in [R501](Yin_R_A0501_v1.md#finding). |
| [Finding](#finding) | [C586](../../claims/Yin_C_A0586_v1.md#the-polynomial-word-algorithm) | Bit estimates and uniform scan bounds as in [R532](Yin_R_A0532_v1.md#finding). |
| [Finding](#finding) | [C577](../../claims/Yin_C_A0577_v1.md#the-kernel-of-the-permutation-action) | Kernel, coloring states, lattice restrictions and [finite permutations](../../claims/Yin_C_A0577_v1.md#the-permutation-model) as in [R522](Yin_R_A0522_v1.md#finding), with both new central tests checked here. |
| [Finding](#finding) | [C467](../../claims/Yin_C_A0467_v1.md#selected-characters) | Monomial character blocks and singular values as in [R408](Yin_R_A0408_v1.md#finding), now with argument \(r/2\). |
| [Finding](#finding) | [C556](../../claims/Yin_C_A0556_v1.md#statement) | Simultaneous fixed orders, sums and powers, inclusions and conjugation as in [R500](Yin_R_A0500_v1.md#finding). |
| [Finding](#finding) | [C555](../../claims/Yin_C_A0555_v1.md#passing-to-systems-on-torsion-free-groups) | Section embedding and permutation construction for finite extensions as in [R499](Yin_R_A0499_v1.md#finding). |
| [Finding](#finding) | [C590](../../claims/Yin_C_A0590_v1.md#simultaneous-tests-with-finite-presentations) | Simultaneous rejection scheme and word algorithms as in [R536](Yin_R_A0536_v1.md#finding). |
| [Finding](#finding) | [C590 on fields](../../claims/Yin_C_A0590_v1.md#evaluation-at-every-prime) | Characteristic-zero argument as in [R536](Yin_R_A0536_v1.md#evaluations-and-inspection-limits). |
| [Finding](#finding) | [C466](../../claims/Yin_C_A0466_v1.md#a-rational-logarithm-approximation) | Rational upper tests at every Gram value including zero as in [R410](Yin_R_A0410_v1.md#finding). |
| [Finding](#finding) | [ES05](../literature/ES05/Yin_U001.md#es05-u001) | Theorem 5 with left convolution, zero omitted and unnormalized matrix trace. |
| [Finding](#finding) | [C587](../../claims/Yin_C_A0587_v1.md#finite-cyclic-coordinates) | Finite cyclic model, [evaluation comparison](../../claims/Yin_C_A0587_v1.md#two-evaluations-of-an-inverse) and positive characteristic as in [R533](Yin_R_A0533_v1.md#finding). |
| [Finding](#finding) | [C559](../../claims/Yin_C_A0559_v1.md#polynomial-tests-for-the-two-assertions) | Product with an arbitrary sofic factor as in [R503](Yin_R_A0503_v1.md#finding). |
| [Finding](#finding) | [Thom](../../literature/pdf/Tho10.pdf#page=11) | Remark 3.5 and its central quotient hypothesis, with the direct models checked independently. |
| [Finding](#finding) | [C659](../../claims/Yin_C_A0659_v1.md#the-determinant-question-on-the-common-kernel) | Comparison only with the two earlier detecting-map criteria as in [R610](Yin_R_A0610_v1.md#finding). |

---
author: Yin
---

# Independent review of central covers for ordered quotients

## Finding

At 2026-12-14T17:13 UTC I independently reviewed for Yin the entire [C631 v1 candidate](../../claims/Yin_C_A0631_v1.md#decision-initial) dated 2026-12-14T17:10 UTC.
Its unfiltered Git blob was `0b3b51aed27b66f3a21b79c5eb70d20d5e3ad58b`.
I worked in a separate agent context and took no part in developing the argument.
I received the locator, hash and scope without development dialogue, author defenses or prior findings on the candidate.
I formed my findings from the candidate, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) and the mathematical inputs before consulting supporting reviews and a format example.

I found no gap in the proof of (2) under (1), the presentation criterion (3) or the application to every stated extension over the group in C630.
The finite extension conclusion concerns nonnegativity of the omitted-zero logarithm.
The general lower-bound questions of A0006 remain open in this argument.

### Central relations and signs

Adjoining a free abelian summand mapping onto \(Z\) leaves the lifted cocycle in the original summand and provides characters on all new coordinates.
The normalized cocycle identity gives associativity, and substitution of \((x,x^{-1},x)\) checks both inverse products.
The resulting surjection onto \(B\) has central kernel \(\ker\theta\).
In particular every lifted word used to define \(R\) lies there.
Any element of \(A\cap R\) has a positive multiple in the integral span of these words, so its image in the ordered group \(Z\) is zero.
This proves that \(\eta\) survives saturation, even if the kernel of \(\theta\) has infinite rational rank.

On any finite-dimensional subspace of \(\mathbb Q\otimes A\) the restricted characters span the full rational dual.
Otherwise a nonzero common annihilator could be multiplied into \(A\), contradicting separation.
On \(R+\mathbb Q u\) for \(u\notin R\) we may thus realize a functional killing \(R\) but detecting \(u\) by a finite rational combination.
Clearing denominators gives a character on the whole group that descends to \(A'\).
This proves separation on \(A'\) without assuming that arbitrary integer characters extend from a subgroup.

After reversing the negative words, a convex combination giving zero in rational coordinates would also exist over the rationals.
Indeed the affine equations on the strictly positive support have a rational parametrization, and positivity persists on an open neighborhood of the given parameters.
Clearing denominators would give a nonempty sum of positive elements equal to zero in \(Z\).
For the closest point \(w\) of the real convex hull to zero the right derivative of squared norm toward \(u_i\) is \(2\langle w,u_i-w\rangle\ge0\).
Thus all the signs are strict and survive rational approximation, followed by the same dual argument on \(A'\).
The empty list needs no separating first character.

In the well-ordered list of characters, elements vanishing before a given position and those vanishing through it form convex subgroups.
At each occupied position their quotient is a nonzero subgroup of \(\mathbb Z\).
Two positive elements starting there dominate one another by integer multiples, whereas every multiple of an element starting later lies below both.
This accounts for every jump, including when the list is infinite.
The order with \(Q\) first is bi-invariant because its kernel is central and \(Q\) is bi-ordered.
Convexity puts each remaining jump above the kernel and identifies its quotient with a jump quotient of \(Q\).
Trivial kernels or quotients simply omit the corresponding jumps.

### Transfer to the original extension

The projection \(G'\to B'\) is onto by surjectivity of \(\pi\), and its kernel is exactly \(K\times\{1\}\).
C568 applies there at every jump by the first alternative alone, independently of the action or twisting.
For a listed word trivial in \(G\), the corresponding quotient relation was imposed in \(B'\), so both components of the lifted word are trivial.
A nontrivial word stays nontrivial by projection to \(G\).
When the image in \(Q\) is nontrivial it determines the sign in both ordered quotients.
Otherwise the imposed relations and the simultaneous character test give precisely the zero and strict signs in \(B\).
These are the two tests of C630 for the very same tuple.
No global preservation of the order by \(\eta\) is needed.

I checked that the transfer uses the original order for the positive presentations of the pivots.
Their constant coefficients survive the finite tests, and their kernel logarithms add because the lifts contribute monomials and conjugation preserves the trace.
The fixed term count and height give the uniform logarithmic tail of C568 (9) for each nonzero numerator and denominator.
For the Gram spectra the continuous majorants \(\tfrac12\log(t+\epsilon)\) give the required upper semicontinuity of the ordinary logarithm.
Clearing a common right denominator changes both sides by the same logarithm per column.
For integral matrices the full minor comparison and C567 (4)–(5) use the regular rank in characteristic zero and the residue series rank at each prime, with only finitely many losses.
Rank zero contributes zero, and restriction to index \(d\) multiplies the omitted-zero logarithm by \(d\) with the summed matrix trace.

### Presentation and application

For \(Q=F/R\), centrality of \(h(R)\) kills \([F,R]\), and torsion-freeness of \(Z\) kills the torsion of \(R/[F,R]\).
Multiplying three section values modulo \([F,R]\) gives the trivial-action cocycle identity because the relation subgroup there is central.
The image cocycle is the one for the normalized section \(hs\).
Surjectivity of \(h\) is unnecessary.
Conjugates of defining relators coincide with their originals modulo \([F,R]\), so finitely many relators give a finitely generated abelian quotient.
After removing torsion, any rational functional can be scaled to take integer values on the finite generating set.
This verifies the sufficient condition while retaining the separate hypothesis on the order of \(Q\).

For the free factor in C630, fix a monomial of positive degree in the Magnus expansion.
Its coefficient is additive under multiplication of series with constant one and all earlier nonconstant coefficients zero in degree and then lexicographic order.
The shift exponent, the base vector in \(T\), the sequence in \(M\), then \(X,Y\) give successive comparisons inside convex kernels.
In \(M\) each nonzero component has a least series degree, and both geometric expansions of \((w_j-1)^{-1}\) have integer coefficients.
The shears preserve the first occupied component and the shift and left translations preserve its leading coefficient.
Thus each occupied position in these abelian layers gives a cyclic jump by the same power comparison.
The finite sequence of convex kernels exhausts the layers even though a layer can have infinitely many jumps.

Simultaneous translation cancels in \(a-b\), and the linear action preserves \(l(a-b)\), also for equal indices.
Therefore the lifted pairing is invariant before applying \(\theta\).
Bilinearity gives associativity in the central factor, and invariance extends the outer action while fixing \(A\).
The zero-coordinate sections have matching products after \(p_n\mapsto 2^n\), whose images generate the dyadics.
This verifies (1) on the whole semidirect product and covers the permutation action of C630 as one instance.

### Sources and limits

I checked the cited arguments at these uses and relied on the earlier independent findings below for their unchanged supporting results.
Removing the later decision selections in memory reproduced the reviewed candidate hashes for C630 and C624.
For C567 and C568 I checked the equation, orbit and logarithm clarifications recorded in R512 and R513.
I accept the [ordered series foundation](../literature/DR97/Yin_U005.md#malcev-neumann-foundation-and-optional-free-field-identification) for \(\mathbb Q((F))\) and the [JZLA20 results](../literature/JZLA20/Yin_U001.md#key-induction) at the scopes used there and in R581.
Local indicability follows for both extensions by considering the quotient image of each nontrivial finitely generated subgroup and then the torsion-free abelian kernel if the image is trivial.
For attribution of the Magnus embedding I used the [AD07 author version check in C376](../../claims/Yin_C_A0376_v1.md#a-nonzero-alternating-coefficient), Theorem 2.11 and remarks 2.12 on p. 6.

For the real separation step I checked [Borwein and Lewis, *Convex Analysis and Nonlinear Optimization*, §2.2, Theorem 2.2.1, p. 30](https://roke.eecs.ucf.edu/Reading/Papers/ConvAnalysis.pdf#page=30).
With the vectors \(u_i\) in their finite-dimensional real coordinate space, (2.2.2) is the excluded convex combination and negating the vector in (2.2.3) gives the required strict signs.
This identifies Gordan's theorem for attribution.
The real argument and the passage to an integer character are proved locally.
I found no unresolved source issue for these uses.
I did not re-audit the external proofs, assess novelty or review completion of A0006.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0631_v1.md#decision-initial) | Open decision of 2026-12-14T17:10 UTC at the recorded blob and all selected inputs at their actual uses. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0631_v1.md#statement) | Lift (1), bounds (2) for every stated extension, rank zero, finite extensions, presentation criterion and application to C630. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0631_v1.md#argument) | Whole proof including saturation, simultaneous strict signs, jump quotients, pullback, presentation (3) and lifted pairing. |
| [Finding](#finding) | [C630](../../claims/Yin_C_A0630_v1.md#passage-through-finite-tables) | Both tests and transfer, [ordered module](../../claims/Yin_C_A0630_v1.md#an-ordered-abelian-group-on-which-a-fixed-element-disappears) and [central extension](../../claims/Yin_C_A0630_v1.md#the-central-extension-and-the-failed-test), with [R581](Yin_R_A0581_v1.md#finding). |
| [Finding](#finding) | [C568](../../claims/Yin_C_A0568_v1.md#statement) | Integer character alternative at each jump for arbitrary actions and twistings, logarithms, full minors and finite extensions, with [R513](Yin_R_A0513_v1.md#finding). |
| [Finding](#finding) | [C567](../../claims/Yin_C_A0567_v1.md#statement) | Ordered series, regular rank, first coefficients and residue losses in (4)–(5), with [R512](Yin_R_A0512_v1.md#finding). |
| [Finding](#finding) | [C624](../../claims/Yin_C_A0624_v1.md#a-free-group-in-the-normalizer) | Cyclic jumps of the Magnus order, with [R575](Yin_R_A0575_v1.md#finding). |
| [Finding](#finding) | [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) | Trace convention, omitted-zero logarithm and the scope of the restricted result. |

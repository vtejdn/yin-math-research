---
author: Yin
---
# Independent review of sums of fractions on subgroup cosets

## Finding

At 2026-12-23T14:26 UTC I found the full [C1421 proposal](../../claims/Yin_C_A1421_v1.md#decision-initial) of 2026-12-23T14:24 UTC proved at its stated scope.
I reviewed it for Yin as an isolated agent with no role in its development.
I received the fixed proposal and checked its mathematical inputs without proposer discussions, defenses or prior findings on the submission.
This finding concerns the claim alone.

### Series division and cuts

The inequalities \(xs\le y\) for all support letters are equivalent to \(x\le\min_s ys^{-1}\), with equality for one letter at that endpoint.
This proves the inverse formula for \(F_p\), and strict increase excludes cancellation of the unique leading contribution.
For the general linear map used in the proof, every nonempty subset of the chosen monomials has a first index and hence a largest label.
At a limit stage the tail following each fixed cancellation therefore has image strictly below that cancelled label, which justifies continuing the recursion until the cardinality bound forces termination.

In the support argument the largest exceptional \(x\) would require a larger input \(y\) with \(ys=F_p(x)\), putting \(x\) back in the reachable set.
Insertion of a letter weakly decreases the output since all subsequent maps preserve order.
The finite alphabet proof in C521 needs no order on group products for its subsequence assertion.
For each start the finitely many prefix counts determine the residual language after any word, so the union over the finite set of starts gives finitely many classes.
The empty word detects the cut and taking a left quotient of the language by \(s\) determines the destination class for every point in a given class.
Consequently \(xs\) lands in precisely the required \(F_p(J)\), and a maximizing letter at any point in \(I\) contributes to \(p_{II}\).
This proves the triangular recursion (4) even without Ore, including complementary cuts, empty or full cuts and zero numerator.

### Relations and the opposite order

The right action extends by the Ore identities, and projection to a nonzero right coset component of a common multiple gives the same condition on subgroups.
The Følner dimension argument uses the domain property already proved.
In the retraction construction \(tu^{-1}\in J\) gives \(P_J(bt u^{-1})u=P_L(b)t\) by right linearity and compatibility.
This handles arbitrary overlaps, including repeated cosets.
Multiplying a finite relation on the right by a single common denominator reduces it to the prescribed module map, so the extension over the division ring is well defined.
Reassembly thus gives finite fraction identities valid under every indicated evaluation and under reversal.

Conjugating the subgroup denominators to write \(xS\) uses only operator identities.
The cut then pulls back by a right translation.
After moving the representative inside each quotient, \(F_{p_j}^{-1}(v(q_j))<z\) verifies (2).
The input \(\xi x^{-1}\) has largest label \(1\), so only \(az\) can supply the leading term, and all outputs drop strictly for smaller monomial inputs.
In the opposite order, every label \(u\) of \(z(p_j^\vee)^{-1}\) satisfies \(u\ge F_{p_j}(z)>s\) for every \(s\) in the support of \(q_j\).
Thus \(us^{-1}>1\), giving the inverse identity at \(z\).
Repeating with \(S^\vee\) proves the other composition and justifies surjectivity on all series.

### Analytic evaluation and two columns

For a single nonzero polynomial C1418 gives full rank and finite logarithm, so the affiliated denominator is a logarithmic unit.
In the matrix of C1421 a diagonal letter \(s\) sends the input at \(u\) to level \(zsu\le F_{p_j}(z)u\), with equality only at \(s_j\).
Every bottom row numerator lies strictly below that column level, and the last column preserves levels.
The comparison survives restriction to the countable subgroup by the right coset decomposition.
Subtracting the size times \(\log t\) gives the integral of \(\log(\lambda+1/t)\) over the full squared singular spectrum, including zero.
For \(t\ge1\) the integrands decrease under a common constant upper bound, so the integrals tend to twice the ordinary logarithm even if the limit is \(-\infty\).
The retained triangular matrix has finite logarithm given by its diagonal.
The Schur complement is \(az+qP^{-1}\mathbf 1=xS\), so the shear formula and unit criterion give (3) and the vanishing equivalence.
An empty remainder gives equality directly.

For the kernel parametrization the test is \(B=y_1-x_1x_2^{-1}y_2\).
With all entries nonzero the other three tests in Question 13 are \(By_2^{-1}\), \(x_1^{-1}B\) and \(By_1^{-1}\).
Row exchange and \(B(-y_2^{-1}x_2)=x_1-y_1y_2^{-1}x_2\) permit every asserted pivot.
If either entry of the second column vanishes, \(B\) is zero or a product of bijections.
Two labels \(g,h\) lie in \(\langle gh^{-1}\rangle h\), as required.

### Source scope

I verified the convention, Theorem 11 and Questions 12–13 in Bergman's final preprint, §§6–9, pp. 10–14.
The finite alphabet assertion also follows from his Theorem 10 by generating words from the empty word by appending letters under subsequence order.
I found no missing source input at the scope used.
I checked the cited project arguments and accepted the external Ore and determinant results at the statements and conventions inspected in the linked source units, without reauditing the original proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1421_v1.md#statement) | Series over commutative fields with any right order, Ore subgroups, (2), complex evaluation and (3), arbitrary subgroup cuts and the two-column cases. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1421_v1.md#argument) | Whole proof from leading division through (4), compatible retractions, reversal, analytic comparison and pivot choices. |
| [Finding](#finding) | [C521](../../claims/Yin_C_A0521_v1.md#word-supports-and-finite-sums) | Subsequence lemma and finite prefix tests. |
| [Finding](#finding) | [Lin06](../literature/Lin06/Yin_U001.md#amenable-domain-localization) | Right Ore conventions and Theorem 2.6 in the domain case. |
| [Finding](#finding) | [C1419](../../claims/Yin_C_A1419_v1.md#decision-reviewed-coset-expansions) | Projection argument and ordinary logarithm limit at the adapted interfaces. |
| [Finding](#finding) | [C1418](../../claims/Yin_C_A1418_v1.md#decision-reviewed-ordered-matchings) | Single entry in (2) and equal-level deletion in (3). |
| [Finding](#finding) | [HS07](../literature/HS07/Yin_U001.md#affiliated-logarithms) | Ring, ordinary determinant, multiplicativity and unit criterion. |
| [Finding](#finding) | [C513](../../claims/Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) | Summed matrix trace and shears. |
| [Finding](#finding) | [Ber19](../../literature/pdf/Ber19--berkeley.pdf#page=13) | Right action, scalar theorem and exact scope of Questions 12–13. |

---
author: Yin
---

# Spectral comparison under changes of virtually abelian markings

## Finding

At 2026-12-25T00:23 UTC I independently checked for Yin the [initial submission of C1810 v1](../../claims/Yin_C_A1810_v1.md#decision-initial) dated 2026-12-25T00:21 UTC.
I worked in a separate agent context and took no part in developing the proof.
I received the fixed proposal and the review scope, then inspected its mathematical inputs without proposer discussion, defenses or prior findings on the submission.
The argument establishes the full statement, including both examples of sharpness.
I found no gap requiring correction.

### Recovering the cosets

The core \(B\) has index at most \(h=k!\) and is central in its normal centralizer \(A\).
In the product defining the transfer, the factor for \(aa'\) at \(s\) splits into the factor for \(a\) at \(\overline{a'}s\) and that for \(a'\) at \(s\).
The factors commute in \(B\), so the map is multiplicative.
Its restriction to \(B\) is injective by torsion-freeness, and each element of its kernel has a positive power in \(B\).
Thus \(A\) embeds in an abelian group.

Before identifying the two quotients, the image of the joint kernel in each \(V_j\) already has finite index by surjectivity of the marking.
The suffixes of any kernel word give the telescoping factorization in the proposed generators, with empty representatives at both ends.
The commutator length is bounded by \(2h^2+2(2h^2+1)\).
Consequently a representative trivial modulo \(A_0\) centralizes the intersection of that kernel image with \(B_1\) on the other side.
Every element of \(B_1\) has a power in this intersection and its conjugate stays in \(B_1\), where taking that power is injective.
The reverse implication follows with the indices exchanged, so both projections of \(Q\) are injective as well as onto.
In particular \(q\le h\), and every abelian test in the proposed box expands to length at most \(2p_i h(2h^2+1)R'\le R\).

### Applying the two comparisons

The copy at \(gK\) is well defined since \(K\) centralizes \(W_i\).
In the semidirect product, successive nontrivial vertex syllables have distinct consecutive cosets because the intervening \(D\)-element stays outside \(K\) under multiplication by \(K\) on either side.
Thus the centered alternating products have zero expectation, also for the von Neumann algebras by separate normality and centering.
The argument includes \(K=1\) and \(K=D\).

Terms \(bxc\) on the changing side collect as \(bcx\), even for noncommuting base coefficients.
The neighbors give a finitely generated virtually abelian direct product, so the finite-index \(L\) is finitely generated and torsion-free abelian.
The left coset matrices work without normality of \(L\).
On the other factor the equation \(a r_s=r_{\bar a s}b(a,s)\) gives the same column permutation in both evaluations.
The summed fiber traces require division by \(mq\), and the bounded selfadjoint laws determine both \(J_1\) and the open positive mass.
For each fixed test the paired coefficients coincide almost everywhere, and the bound of C1807 is independent of their values.
Only finitely many amplified sizes and permutations occur, so taking the largest threshold and constant and using \(R'\) proportional to \(R\) for large \(R\) is legitimate.

The unchanged \(D\)-tuple costs zero over the common base in each application of C1809.
The base may change between successive applications.
Domain agreement and rank equality for \(X-X^*\) in the square case propagate selfadjointness because trace is faithful.
The bounds telescope for every scale, clipping interval, half-line and smooth test, and equality of restrictions to a polar Borel set is transitive.

### Integrability and the lower bounds

The expanded graph imposes exactly the original relations.
Every finite direct product with repetitions of its vertex groups is torsion-free and abelian-by-finite by taking a normal core.
With trivial kernel in C456 (3), the only finite subgroup of the quotient is trivial, giving denominator one.
Coset restriction and C1807 at free rank zero give finite omitted-zero logarithms on all these products.
This verifies both hypotheses of C1294, part 2.
At a defined evaluation ordinary inverses agree with relative inverses, and both bounded matrices in C1753 (1) are over the complex group ring.
Their finite logarithms yield finite positive and negative logarithmic parts for \(X\), in particular the Brown measure hypothesis at every intermediate group.

The first extra exponent relation for the cyclic marking has word length \(N+1\).
For \(N+1-w^{-1}-Nz\) the two-variable mean logarithm is \(\log(N+1)\).
After substitution and multiplication by \(z^N\), the polynomial has leading coefficient of modulus \(N\) and no root outside the unit disk by the factorization in [C1799 v2](../../claims/Yin_C_A1799_v2.md#an-exact-difference-for-three-terms).
Thus the mean is \(\log N\), and zero kernel masses allow the same lower bound in the regularized supremum.
For \(N=4j+1\), the [probability that both real parts are positive](../../claims/Yin_C_A1804_v1.md#sharpness) is \((j+1/2)/N\) on the curve versus \(1/4\) on the torus.
Both marginal sign probabilities are \(1/2\), so the positive polynomial \(8+(z+z^{-1})(w+w^{-1})\) has discrepancy \(1/(2N)\) above eight and hence on the complementary singular interval.
The first example uses the allowed variation of scalar inputs.

The review uses the accepted prerequisites at the interfaces below, with their existing independent coverage.
It does not reassess the full proofs of those prerequisites or a broader Task contract.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1810_v1.md#statement) | All graph and marking hypotheses, scalar uniformity, domains, ranks, (1), integrability, clipping, spectral half-lines, Brown measures and sharpness. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1810_v1.md#argument) | Whole proof from the centralizer transfer through coset recovery, amalgamated freeness, fiber tests, successive changes, determinant class and both examples. |
| [Finding](#finding) | [C399 v4](../../claims/Yin_C_A0399_v4.md#decision-reviewed-regular-graph-filtrations) | Left coset matrices and trace multiplier for arbitrary finite index. |
| [Finding](#finding) | [C1807](../../claims/Yin_C_A1807_v1.md#decision-reviewed-central-rate) | Uniform regularized and half-line estimates on the fibers, abelian finiteness and the two lower bounds. |
| [Finding](#finding) | [C1809](../../claims/Yin_C_A1809_v1.md#decision-reviewed-free-affine-tests) | All conclusions for two tuples over the neighbors with finite test sizes and one unchanged tuple. |
| [Finding](#finding) | [C456](../../claims/Yin_C_A0456_v1.md#decision-reviewed-elementary-actions) | Equation (3) for the trivial kernel and torsion-free elementary amenable quotient. |
| [Finding](#finding) | [C1294](../../claims/Yin_C_A1294_v1.md#decision-reviewed-graph-products) | Individual groups, part 2, over the complex numbers with repetitions. |
| [Finding](#finding) | [C1753](../../claims/Yin_C_A1753_v1.md#decision-reviewed-sparse-difference) | Exact difference (1) for the unit built from a rectangular regular expression. |

---
author: Yin
---

# Independent review of the local power test and commuting Gram squares

## Finding

At 2026-12-28T13:51 UTC I completed an independent check for Yin of the whole statement and argument in the [initial proposal of C2200 v1](../../claims/Yin_C_A2200_v1.md#decision-initial).
I had no part in developing the proof.
I read the fixed proposal in an isolated context and checked the two selected inputs at their uses, without development discussions, author defenses or prior findings on this proposal.
I find the proof valid for both classes of functions and for the two versions of the run bound.

### Affiliated operators and the spectral cut

The rank estimate in the proof works for unbounded errors.
The kernel of the error lies in the domain of the sum with a bounded operator of norm \(B\) and meets its absolute spectral subspace above \(B\) trivially.
The finite trace dimension inequality gives the stated bound.
In the telescoping product each term has rank at most that of its discarded factor, so the change from \(L\) to \(L^2\) still gives a positive decay exponent.
For a nonzero abelian coefficient, torsion freeness gives a torus, and the separating coordinate makes the leading coefficient a single nonvanishing monomial of constant modulus.
The circle length estimate is uniform even for multiple roots, since each root contributes at most \(O(u^{1/w})\) when the degree \(w\) is positive.
This proves nullity of the zero set and the inverse tail estimate in the regular trace, with just the factor \(k\) for the diagonal amplification.
Degree zero gives a bounded inverse.

### The induction on constant preimages

Conjugating the amplification by the indicated permutation transfers the spectral cut as well as the group action.
Intertwining for the selfadjoint operators then gives the second identity of (5), whereas the first uses global commutation.
For (7) there are at most \(bsF\) possible product expressions on each side across all rows, using the union of the labels of \(B\).
One may compare all these expressions even where their matrix coefficients vanish.
Hence (6) suffices to keep the equality pattern fixed.
Right division by the matching expression at \(j_0\) cancels the last label and gives exactly the conjugation coordinate of that term.
Consequently cancellation at any old row survives (8), including rows introduced by multiplication.
Each multiplication increases both the number of rows and the size of the union of labels by a factor at most \(b\).

After the \(bF\) possible deletions and the coloring, at least \(R_a^{b^2+1}\) indices remain.
Each restriction makes a new pair commute permanently, leaving at least \(R_a\) indices after all restrictions.
The coordinates of \(c_i\) generate \(K_i(J')\), and their fixing \(p\) characterizes a constant preimage.
Equal tuples therefore have the same retention decision.
On a fiber for the violating position \(l\), its differences centralize every coordinate of \(c_i\).
This implies commutation on that fiber even when \(l=i\).
The strict fiber bound follows from the stopping rule, and the subsequent \(b\) selections preserve distinctness for \(l\) and every previously distinct position.
This proves the decrease of \(a\) with the required child list size.
The child column is fixed before applying induction to the tests on that list.

### Elimination and the exponent

With no constant positions, the surviving tests vanish at the target row on the left of (5), and a nonvanishing multiplier has dense range on the cut.
For the other calls, expansion in matrix units leaves at most \(bk^2\) fixed right factors.
The left dependence over the abelian fraction field eliminates their coefficients without moving any group element through \(B_p\).
Independence of the Puiseux germs allows successive leading-term elimination by an invertible complex change of basis, which preserves nontriviality of the coefficient vector.
For either option, left division by \(h\) stays in \(\mathcal W\).
Right division by \(f(X)\) costs at most \(\lceil\alpha\rceil\) powers in each child term and leaves strictly positive orders in all remaining ratios.
The cut can be fixed for the finite collection of lists and basis changes before choosing \(m\).
After \(\lceil m/\delta\rceil\) iterations every remaining product of ratios divided by \(x^m\) is bounded there.
This justifies (9) without requiring a common decay exponent for all its coefficients.

At the root, the inverse on the cut exceeds \(1/(2u)\) throughout \((0,u]\) for small \(u\), including the upper endpoint.
Finite total trace extends (2) to \(u=1\), and integrating the bound at \(u=e^{-t}\) gives the finite negative logarithmic part off the kernel.
An empty cut is harmless.
Any finite independent selection of attainable Puiseux germs admits a common denominator and cut, so the dimension conclusion follows as stated.

### The application to strings

Integrality of \(qT_j\) and its norm bound in C2074 give at most \(K\) labels for \(T_j\) and \(1+K^2\) for \(X_j\).
Twisting by the character on the support subgroup preserves the trace and gives the required sign symmetry.
Both factors of \(X_j\) are injective, and the small singular subspace of \(I-T_j\) gives trace at least \(c/t\) for \(X_j\) through \((1+K/q)e^{-t}\).
Thus zero is an accumulation point and (2) fails.
The bounds on the embedded positive invertible \(D_{j-1}\) give the comparison in C2190, and the run supplies its conditional moments and nondegeneracy.

For the normalized trace, the commuting left and right actions on the identity vector give exactly the mixed integrals used in the proof, by the conditional expectation identity.
The least root has a positive quadratic lower bound on the spectrum and is invertible as a function near zero on the positive side.
Simplicity and compactness keep every other root uniformly positive.
The joint law on the small positive \(Y\) interval is therefore supported on \(x=\psi(y)\).
It follows that \(\|(C-\psi(Y))Q\|_2^2=0\), and faithfulness gives (11) with no global commutation assumption at that step.
Selfadjointness makes the cut reducing, so a finite composition uses a common smaller cut and has orders \(2^{i-j}\).
The same argument applies directly under (11).
Only the selected later squares must commute globally with \(X_i\).
Their distinct orders contradict the lower trace estimate if there are \(M\) of them.

I used C2074 and C2190 at their selected interfaces and found no missing substantive input there.
C2037 supplies the attribution for the method and C2194 a comparison.
The proof gives its own separation argument.
This review does not re-audit the input proofs, external sources or the full determinant questions.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Initial proposal](../../claims/Yin_C_A2200_v1.md#decision-initial) | The proposed test and run consequence with the two selected inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2200_v1.md#statement) | Both alternatives in (1), the power bound, logarithm, dimension and both versions of (3). |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2200_v1.md#argument) | Whole proof including (4)–(11), all selections, elimination and finite composition. |
| [Finding](#finding) | [C2074](../../claims/Yin_C_A2074_v1.md#decision-reviewed-repeated-gram) | Signed infinite string, injectivity, norm bounds and logarithmic scale lower estimate. |
| [Finding](#finding) | [C2190](../../claims/Yin_C_A2190_v1.md#decision-reviewed-conditional-half) | Applicability of the conditional law and separation and inversion of the least root. |

---
author: Yin
---

# Independent review of quadratic observations of weights

## Finding

At 2026-12-22T07:47 UTC I found that the [argument of C1253 v1](../../claims/Yin_C_A1253_v1.md#argument) establishes its full [statement](../../claims/Yin_C_A1253_v1.md#statement) for unital complex \(C^*\)-algebras, with the normality and approximation conclusions on von Neumann algebras.
The reviewed file had Git blob hash `9a35e4a15b8c2d8893855164c96b9f0a981a0f2a`.
I reviewed it for Yin as an isolated agent with no role in proof development.
I formed my findings from the statement, argument and necessary mathematical and source inputs before consulting assessment rows and prior reviews of the inputs.
This review makes no Task completion judgment.

### Recognition and the two couplings

In (4) the mixed coefficient is \(-PL=-B^*C\), and the mark coefficient is \(C^*RC+L^*PL=C^*C\).
Dropping the last square gives the comparison from the empty fitting to the given one, while the substitution \(z=Lw\) gives the reverse comparison.
These are admissible block substitutions in C1186 (6), and adjunction carries them to (7).
Zero changes of marks compare any empty or zero mark to the scalar zero, including in dimension zero.
The projection version of the coupling also includes zero.

Splitting at an empty fitting suffices because the extra zero fitting columns leave \(R\) unchanged.
The two rotations in [C1068](../../claims/Yin_C_A1068_v1.md#quadratic-observation) use scalar unitaries allowed by both comparisons.
Doubling and then averaging give additivity without cancellation.
If \(f(h)=\infty\), comparison with a smaller positive rational multiple gives \(f(th)=\infty\) for \(t>0\), while finite values admit the rational squeeze.
Applying (1) at \(h^{1/2}\) identifies the recovered weights.

Conversely, substituting the second minimizer into the augmented Gram inequality leaves a positive square above the first minimum.
In the resulting diagonal sum the coefficient of \(H_{ab}\) from the two terms is \((UU^*+WW^*)_{ba}=\delta_{ab}\), since both mixing matrices have central entries.
Thus comparison needs no trace property.
Formula (3) gives splitting and preserves order, addition and scaling, including \(0\cdot\infty=0\).
Finite sums are continuous on the extended nonnegative half-line, and the inverse is a single coordinate at each positive element.

At unit mass the norm bound makes differences legitimate and both square expansions yield the same \(I+M+M^*\) term.
In the reverse direction I checked the state identification in C1186 item 2 through [state recovery](../../claims/Yin_C_A1060_v1.md#recovering-the-state) and the selfadjoint test in (10), also covered by [R1137 v2](Yin_R_A1137_v2.md#finding).
For the two counting weights the coordinate bound \(n/2\) forces both cross-sums to diverge for \(n>0\), while a singleton projection separates the weights.
The empty matrix gives equality at zero.

### Domains and approximation

For each fixed fitting matrix the resolvent bound \((1+\|B\|^2)^{-1}I\le R\le I\) makes finiteness equivalent to \(\varphi(x^*x)<\infty\) for every left mark entry \(x\), or \(\varphi(xx^*)<\infty\) on the right.
The two norm inequalities give the left ideal, and adjunction gives the right ideal.
If only \(q_{\mathrm R}(x)\) is finite then \(x^*\) belongs to the finite left ideal and fails the trace equality there.
The zero set tests faithfulness since every positive element is a square.
With normality on each side, increasing dyadic approximations by spectral steps extend agreement on projections to every positive element.

Finite subsums in Hiai's decomposition form one increasing net for all systems, including the empty subsum for zero.
Every nonzero subsum normalizes at the identity.
Directedness gives simultaneous lower approximations for each finite list of diagonal values, also when a summand diverges.
For an increasing net of normal pairs this proves additivity of the supremum, and exchanging the two suprema proves normality.
For all dominated finite normal observations, the converse starts with an existing pair, so additivity is available and the exchange of suprema needs no directedness of that collection.

### Sources

I verified the cited statements and their applicability in the indicated editions and found no outstanding attribution issue.
I accepted the external results at statement level without auditing the original proofs.
[Blackadar, 8 February 2017, II.6.7.1](../../literature/pdf/Bla06--author-2017-02-08.pdf#page=134) allows infinite values without a density requirement.
His II.2.3 and II.3.1, pp. 63–67, apply to the matrix algebras and to the closed subalgebra of matrices over the center.
The [Hiai conventions](../literature/Hia20/Yin_U001.md#hia20-u001) match arXiv v1, pp. 4–5 and Definition 7.1.
Blackadar III.2.2.22 gives the stated density test.
[Hiai, Theorem 7.2](../../literature/pdf/Hia20--arxiv-v1.pdf#page=63) uses positive predual functionals for arbitrary normal weights, with no semifiniteness assumption.
Hiai credits Haagerup and attributes the implication \(\mathrm{(iv)}\Rightarrow\mathrm{(v)}\) to Pedersen and Takesaki.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1253_v1.md#statement) | All three parts, including the weakened rules, infinite values and zero dimensions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1253_v1.md#argument) | Whole argument in both orientations, including the counterexample, domain tests and both supremum characterizations. |
| [Finding](#finding) | [C1186 v2](../../claims/Yin_C_A1186_v2.md#decision-reviewed-symmetric-spaces-and-valuations) | Quadratic Definitions 1–2, state identification in item 2 and the finite coupling. |
| [Finding](#finding) | [Hia20 U001](../literature/Hia20/Yin_U001.md#dominated-normal-functionals) | Theorem 7.2 (i), (iv) and (v), pp. 63–64, and the common net of finite subsums. |
| [Finding](#finding) | [Blackadar III.2.2.22](../../literature/pdf/Bla06--author-2017-02-08.pdf#page=279) | Equivalence of semifiniteness and \(\sigma\)-weak density of the finite left ideal for a normal weight. |
| [Finding](#finding) | [Blackadar II.2.3 and II.3.1](../../literature/pdf/Bla06--author-2017-02-08.pdf#page=71) | Continuous functional calculus, positivity, order and square roots. |
| [Finding](#finding) | [AP18 Section 2.2](../../literature/pdf/AP18.pdf#page=37) | Author draft, pp. 31–33, especially Proposition 2.2.1 and Corollary 2.2.3 on spectral projections and dyadic approximation. |

---
author: Yin
---
# Complex ranks and marked convergence from a logarithmic determinant estimate

The main agent developed these implications for Yin on 13 December 2026 UTC for the [shared coefficient problem](../strategies/Yin_S_A0024.md#route).
They use the summed approximation of [C472](Yin_C_A0472_v1.md#statement) and the finite matrix estimate of [C475](Yin_C_A0475_v1.md#statement).
For comparison, [Jaikin-Zapirain's sofic coefficient argument](../audits/literature/JZ19/Yin_U001.md#base-change-proof) uses the regular closure, finite approximations and centralizers.
Here the determinant estimate is imposed on the group under test.

## Statement

Let \(G\) be a discrete group.
Use left convolution, regular rank given by the trace of the range projection, and the group trace summed on the matrix diagonal.
Let \(\mathcal P_G\) be the logarithmic Fuglede–Kadison determinant omitting the zero singular values.
Suppose that, for some \(C\ge0\),
\[
      \mathcal P_G(W)\ge-C k\log(2+\|W\|_{\ell^1})
                \quad (k\ge1,\ W\in M_k(\mathbb ZG)),               \tag{1}
\]
where the norm is the sum of absolute coefficients over all entries and group labels.

1. For a finite rectangular matrix over \(KG\) with \(K\subset\mathbb C\), two field embeddings of \(K\) into \(\mathbb C\) agreeing on \(K\cap\overline{\mathbb Q}\) give equal regular ranks.
   Every complex rank is a limit of ranks of matrices over \(\overline{\mathbb Q}G\) of the same size, with the same available group labels.
   Consequently if the ranks over \(\overline{\mathbb Q}\) lie in a fixed closed subset of \(\mathbb R\), the same holds over \(\mathbb C\).
2. Under the original bound \(D(G)\), equivalently (1) with \(C=0\), the ranks agree under **any** two embeddings of \(K\).
   The embedding conclusions in both cases extend to definedness and ranks of finite rational matrix expressions with inverses in the affiliated algebra, with any adjoints first expanded on the given coefficients.
3. Suppose \(G_i\to G\) as marked groups of the same finite rank and (1) holds for the \(G_i\) with one common constant.
   Then it holds for \(G\) with that constant, and for every fixed rectangular complex word matrix \(A\)
   \[
                        \operatorname{rk}_{G_i} A\ \longrightarrow\
                        \operatorname{rk}_G A .                      \tag{2}
   \]
   The conclusion includes sequences satisfying \(D(G_i)\) without a soficity assumption.

In particular on a group satisfying (1), the strong Atiyah assertion over the algebraic numbers implies the one over the complex numbers with the same denominator.
This applies to [torsion-free groups](../tasks/Yin_T_A0001_v1.md#contract), to [finitely presented torsion-free groups](../tasks/Yin_T_A0004_v1.md#contract) and to [groups of bounded torsion](../tasks/Yin_T_A0005_v1.md#contract) under this hypothesis.
For the universal finitely presented torsion-free group of [C413](Yin_C_A0413_v1.md#recursive-torsion-free-quotients-and-two-fixed-words), (1) and the algebraic assertion on that one group would imply the complex assertion on all finitely presented torsion-free groups by subgroup inclusion.
These are conditional deductions.
We do not assume that (1) holds for the whole class of any Task.

## Argument

### Independent parameters

Let \(A(x)\) be a matrix polynomial in \(n\ge1\) commuting variables over \(\mathbb ZG\), padded to size \(k\).
Write \(r=\sup_{z\in\mathbb C^n}\operatorname{rk}_G A(z)\).
We prove that
\[
          \operatorname{rk}_G A(\alpha)=r
       \quad\text{whenever the coordinates of }\alpha
                  \text{ are algebraically independent over }\mathbb Q .
                                                                    \tag{3}
\]
If this fails, take \(\eta>0\) such that the rank at \(\alpha\) is at most \(r-2\eta\).
By [C128](Yin_C_A0128_v1.md#interpolation-on-the-coordinate-ring), the points of rank at most \(r-\eta\) lie on a proper algebraic set over \(\mathbb C\).
The algebraic points in this set lie in the zeros of one nonzero polynomial \(q\) over \(\mathbb Z\).
Indeed the coefficients of a polynomial of bounded degree vanishing on those points solve linear equations over \(\overline{\mathbb Q}\), of which finitely many span the row space.
A nonzero complex solution gives an algebraic one.
Multiply this polynomial by the other members of its list of field conjugates and clear a rational denominator.
This step requires no rank invariance over number fields.

For every algebraic tuple \(\gamma\) with \(q(\gamma)\ne0\), we have
\[
 \mathcal P_G(A(\gamma))
 \le C_0(1+\log^+\|\gamma\|_\infty)
                -\eta\log^+\frac1{\|\gamma-\alpha\|_\infty}          \tag{4}
\]
with \(C_0\) independent of \(\gamma\).
Indeed \(\|A(\gamma)\|\le M\max(1,\|\gamma\|_\infty)^a\) for a degree bound \(a\) and a coefficient bound \(M\ge1\).
In the unit neighborhood of \(\alpha\) the operator norm difference from \(A(\alpha)\) is at most \(L\|\gamma-\alpha\|_\infty\) for some \(L\ge1\).
On the kernel at \(\alpha\) this bounds the norm of the new operator.
Thus the spectral projection of \(|A(\gamma)|\) up to this bound has trace at least the old nullity.
Otherwise the old kernel would meet the spectral space strictly above the bound in positive dimension, by the dimension inequality for projections.
After removing the new kernel the trace left in that interval exceeds \(\eta\).
Integrating the logarithm on this part when the bound is below one and using the upper norm estimate on the rest proves (4), absorbing \(\eta\log L\) in the constant.
The norm estimate alone covers the other distances after the same adjustment.

Apply [C472](Yin_C_A0472_v1.md#decision-reviewed-summed-proximity) to \(\alpha\) and \(q\), with an arbitrarily large approximation constant.
It supplies \(\beta\) with \(q(\beta)\ne0\), hence \(q(\sigma\beta)\ne0\) for every embedding of the number field generated by \(\beta\).
Use \(d\) for its degree and \(J\) for the common denominator ideal.
By [C475, (2)](Yin_C_A0475_v1.md#decision-reviewed-weighted-lattice),
\[
 \sum_\sigma\mathcal P_G(A(\sigma\beta))
       \ge -C_1\left(d+\log[O:J]+\sum_\sigma\log^+\|\sigma\beta\|_\infty\right)
\]
for a constant independent of the field and the tuple, with \(O\) its ring of integers.
Adding (4) over the embeddings contradicts this inequality when the approximation constant exceeds \((C_0+C_1)/\eta\).
This proves (3).
Multiplying by a common denominator extends (3) to rational functions over \(\mathbb Q\) on their open domain.
An independent tuple never zeros a nonzero rational polynomial.

### Algebraic extensions of the parameter field

We need only the finitely generated subfield of \(K\) containing the coefficients in question.
If its transcendence degree is zero there is no extension step for part 1, and [C352](Yin_C_A0352_v1.md#decision-regular-ranks-across-number-field-embeddings) gives part 2 on matrices.
Otherwise take a transcendence basis \(x=(x_1,\ldots,x_n)\) for this subfield and write it as \(\mathbb Q(x)[y]\) by separability and the [primitive element theorem](https://stacks.math.columbia.edu/tag/030N).
Let \(f(x,Y)\in\mathbb Q[x,Y]\) be a primitive irreducible equation of degree \(b\ge1\) in \(Y\).
After clearing denominators in \(x\) and constant denominators, write the matrix as \(A(x,y)\) polynomial over \(\mathbb ZG\).
These multiplications preserve rank at every embedding.
Work over the open locus in \(x\) where the leading coefficient of \(f\), its discriminant and all denominators used are nonzero.

Factor \(f\) over \(\overline{\mathbb Q}\) and normalize the irreducible factors \(f_j\) by setting a chosen leading monomial coefficient to one, with a fixed monomial order.
They remain irreducible over \(\mathbb C\), since a factorization of positive degrees would give a solvable finite system for the coefficients and nonvanishing leading terms over the algebraically closed field \(\overline{\mathbb Q}\), by the [Nullstellensatz](https://stacks.math.columbia.edu/tag/00FV).
The factors are distinct, and the coefficient Galois group permutes them transitively since otherwise an orbit product gives a proper rational factor.
They all have positive \(Y\)-degree \(b_j\) by primitivity and transitivity.
Put \(V_j=\{f_j=0\}\) and \(r_j=\sup_{V_j}\operatorname{rk}_G A\).
Each \(V_j\) meets the indicated open locus densely, since it projects onto that locus with \(b_j\) points per fiber.

Represent the entries by multiplication on \(\mathbb Q(x)[Y]/(f)\) in the power basis, keeping group elements as labels.
This gives a matrix \(A_0(x)\) over the rational function field group ring.
For any \(z\) in the open locus it is scalar-equivalent by evaluation at the roots to the direct sum of \(A(z,w)\) over the \(b\) distinct roots \(w\).
Consequently its rank is at most \(\sum_j b_j r_j\), and its supremum on the open locus equals this upper bound.
To see equality, on each \(V_j\) the set where the rank is at most \(r_j-\eta\) is contained in the zeros of a polynomial \(g_j\) not vanishing identically on \(V_j\), by [C128](Yin_C_A0128_v1.md#interpolation-on-the-coordinate-ring).
As polynomials in \(Y\) over \(\mathbb C(x)\), \(f_j,g_j\) are coprime by irreducibility and Gauss's lemma.
Clearing denominators in their Bézout identity gives a nonzero polynomial in \(x\) that vanishes at every common zero projected to \(x\).
Outside the finite collection of these zero sets, every root on each sheet has rank greater than \(r_j-\eta\).
Let \(\eta\downarrow0\).
By (3), \(A_0\) attains this sum of suprema at every independent tuple.
Every summand must therefore attain its own \(r_j\).

The number \(r_j\) is also a limit of ranks at algebraic points on \(V_j\).
In the preceding avoidance argument the base \(z\) may be chosen algebraic, since a nonzero complex polynomial cannot vanish on an entire product of infinite subsets of \(\mathbb C\).
All roots over such \(z\) are algebraic.
This proves the assertion about limits.

To identify the factor selected by an embedding, extend it from the finitely generated subfield \(K_0\) to \(K_0\overline{\mathbb Q}\) in \(\mathbb C\).
Two embeddings agreeing on \(K_0\cap\overline{\mathbb Q}\) can use extensions with the same action on \(\overline{\mathbb Q}\).
Here is a field argument for this point.
For a finite Galois extension \(L/\mathbb Q\), restriction of the automorphisms of \(K_0L/K_0\) to \(L\) gives precisely \(\operatorname{Gal}(L/(K_0\cap L))\), since its fixed field in \(L\) is \(K_0\cap L\).
For any finite list of algebraic coefficients in the factors, choose such an \(L\) containing them.
Arbitrary extensions of the two embeddings to \(K_0L\) restrict to automorphisms of \(L\).
The quotient of these restrictions in the order \(\sigma_2^{-1}\sigma_1\) fixes \(K_0\cap L\), so precomposing the second extension with an automorphism over \(K_0\) arranges agreement on \(L\).
This finite version suffices.
Equivalently the simultaneous choices for all finite Galois \(L\) exist by compactness of the product of the finite sets of extensions, using the compositum for each finite list of compatibility conditions.
The original pair \((x,y)\) belongs to one specified component, and the two images consequently belong to the same component as each other.
They have the same rank.

Under \(D(G)\), the ranks \(r_j\) are all equal.
A coefficient automorphism carrying \(f_j\) to another factor carries its algebraic points bijectively to those of the new factor.
By C352 the ranks at the paired points agree, and the algebraic points realize each supremum as a limit.
This proves unrestricted invariance under the stronger hypothesis.

For a finite rational expression, use the [linear system for an actual inverse](Yin_C_A0347_v3.md#an-actual-linear-system-and-its-spectral-comparison).
At each defined stage the output has the form \(d'-ca^{-1}b'\) with group-ring blocks and a square affiliated unit \(a\).
Block elimination in the affiliated ring gives its rank as the rank of the full block minus the size of \(a\).
Full rank of a square block is equivalent to affiliated invertibility.
Induction through the expression therefore transfers definedness and rank in both directions.
No embedding is required to preserve complex conjugation.

### Uniform interpolation and marked limits

Under marked convergence the traces of all fixed word polynomials are eventually constant.
The coefficient norm of an integral word matrix after collecting the group labels is eventually the same as in the limit.
For any fixed integral matrix use the [polynomial majorants of C466](Yin_C_A0466_v1.md#a-rational-logarithm-approximation) on a common squared norm interval.
They pass the lower bound (1) to the limit by taking each polynomial first, then decreasing to the omitted-zero logarithm.
This applies to every integral matrix in the limit since it lifts to a word matrix.

For fixed algebraic coefficients, apply (2) of C475 to a fixed integral polynomial representation and the fixed tuple of all its coefficients.
At every embedding other than the chosen one the logarithm has a common upper bound by the coefficient norm.
Subtracting these upper bounds gives a uniform lower bound at the chosen embedding, independent of \(i\).
A common upper bound on the positive part of the logarithm now bounds the mass of the singular values in \((0,\epsilon]\) by \(C_2/|\log\epsilon|\) for \(0<\epsilon<1\).
The same estimates hold in the limit.
Weak convergence of the singular value laws follows by polynomial approximation on a common compact interval for the squared singular values.
Using a continuous function equal to one at zero, supported in \([0,\epsilon]\) and taking values in \([0,1]\), then letting \(\epsilon\downarrow0\), gives convergence of nullities and ranks.

For fixed complex coefficients take the component \(V_j\) of the parameter description above containing the specified point.
On each group its rank is the maximum on this component.
There is a common sequence of finite averages of ranks at algebraic points approximating the maximum, uniformly over the groups.
Indeed let \(E_l\) be the scalar polynomials of degree at most \(l\) restricted to \(V_j\), and \(h_l=\dim E_l\).
Fix a degree bound \(c\) for the matrix polynomial.
Use \(h_{l+c}\) algebraic points of \(V_j\) with evaluations forming a basis of \(E_{l+c}^*\).
They exist by the same polynomial avoidance argument with one arbitrary nonzero restriction, which gives Zariski density of the algebraic points.
These points are fixed before the choice of group.
For a given group, multiplication by the matrix polynomial on \(E_l\) with the input coordinates has rank at most the sum of the ranks at the chosen points, by evaluation on the output.
It has rank at least \(h_l r_j\), by evaluating at \(h_l\) independent points of rank greater than \(r_j-\eta\) and letting \(\eta\) decrease, as in C128.
Here \(r_j\) refers to the maximum for that group.
The average of the chosen algebraic ranks therefore lies between \(r_j h_l/h_{l+c}\) and \(r_j\).
The ratio tends to one by the Hilbert function estimate of C128, independently of the group.
Since the matrix size is fixed, convergence for the finite algebraic averages proves (2).
When all original coefficients are algebraic the preceding algebraic argument already suffices.

Finally rank and nullity sum to the number of columns.
The lattices \(\mathbb Z\) and \(\ell(G)^{-1}\mathbb Z\), where \(\ell(G)\) is the finite least common multiple of the orders of finite subgroups when defined, are closed and contain all integers.
The Atiyah implications now follow from part 1 and the right-coset trace identity for subgroup inclusion.

## Current assessment

[Selected decision](#decision-reviewed-complex-ranks)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-13T18:10 |
| status | open |
| reason | The application of the simultaneous approximation inequality, the passage through a finite field extension and the uniform comparison on marked limits await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Field embeddings, limits of algebraic ranks, rational expressions, marked convergence and the conditional Atiyah implications. |
| argument | [Argument](#argument) | Loss of rank, comparison of the two summed bounds, specialization on each component, linear systems and common finite interpolation. |
| dependency | [C472](Yin_C_A0472_v1.md#decision-reviewed-summed-proximity) | Total proximity outside a fixed hypersurface, with all embeddings and the common denominator ideal. |
| dependency | [C475](Yin_C_A0475_v1.md#decision-reviewed-weighted-lattice) | The estimate with one constant on the group, for matrices over any number field. |
| dependency | [C128](Yin_C_A0128_v1.md#decision-rank-strata-at-fixed-support) | Algebraicity of sublevels, rank maxima and interpolation on coordinate rings. |
| dependency | [C352](Yin_C_A0352_v1.md#decision-regular-ranks-across-number-field-embeddings) | Invariance over number fields for the stronger hypothesis only. |
| dependency | [C347](Yin_C_A0347_v3.md#an-actual-linear-system-and-its-spectral-comparison) | The linear system for rational expressions and full-rank pivots. |
| dependency | [C466](Yin_C_A0466_v1.md#a-rational-logarithm-approximation) | Decreasing polynomial tests for passage to marked limits. |
| dependency | [Field and polynomial facts](#algebraic-extensions-of-the-parameter-field) | The26b, Tags 030N and 00FV, in characteristic zero and over the algebraic closure of the rationals. |
| dependency | [C413](Yin_C_A0413_v1.md#recursive-torsion-free-quotients-and-two-fixed-words) | The universal group for the stated application to finitely presented torsion-free groups. |
| support | [JZ19](../audits/literature/JZ19/Yin_U001.md#base-change-proof) | Comparison with the sofic coefficient argument and its hypotheses. |

### Decision reviewed-complex-ranks

| Field | Value |
| --- | --- |
| date | 2026-12-13T18:19 |
| status | proved |
| reason | A rank drop contradicts the summed height estimates. Restriction of scalars resolves every component, and the same finite interpolation nodes give uniform approximation for marked limits. The conclusion requires the stated group bound. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Field embeddings, limits of algebraic ranks, rational expressions, marked convergence and the conditional Atiyah implications. |
| argument | [Argument](#argument) | Loss of rank, comparison of the two summed bounds, specialization on each component, linear systems and common finite interpolation. |
| dependency | [C472](Yin_C_A0472_v1.md#decision-reviewed-summed-proximity) | Total proximity outside a fixed hypersurface, with all embeddings and the common denominator ideal. |
| dependency | [C475](Yin_C_A0475_v1.md#decision-reviewed-weighted-lattice) | The estimate with one constant on the group, for matrices over any number field. |
| dependency | [C128](Yin_C_A0128_v1.md#decision-rank-strata-at-fixed-support) | Algebraicity of sublevels, rank maxima and interpolation on coordinate rings. |
| dependency | [C352](Yin_C_A0352_v1.md#decision-regular-ranks-across-number-field-embeddings) | Invariance over number fields for the stronger hypothesis only. |
| dependency | [C347](Yin_C_A0347_v3.md#an-actual-linear-system-and-its-spectral-comparison) | The linear system for rational expressions and full-rank pivots. |
| dependency | [C466](Yin_C_A0466_v1.md#a-rational-logarithm-approximation) | Decreasing polynomial tests for passage to marked limits. |
| dependency | [Field and polynomial facts](#algebraic-extensions-of-the-parameter-field) | The26b, Tags 030N and 00FV, in characteristic zero and over the algebraic closure of the rationals. |
| dependency | [C413](Yin_C_A0413_v1.md#recursive-torsion-free-quotients-and-two-fixed-words) | The universal group for the stated application to finitely presented torsion-free groups. |
| support | [JZ19](../audits/literature/JZ19/Yin_U001.md#base-change-proof) | Comparison with the sofic coefficient argument and its hypotheses. |
| review | [Independent finding R418](../audits/reviews/Yin_R_A0418_v1.md#finding) | Full implication including the two distinct embedding hypotheses, expression coefficients, marked convergence and the conditional Atiyah applications. |

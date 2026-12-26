---
author: Yin
---

# Polynomial relations and opposite rank residues

## Finding

At 2026-12-26T21:56 UTC I independently reviewed the full statement and argument of [C2011 v1, initial decision of 2026-12-26T21:53 UTC](../../claims/Yin_C_A2011_v1.md#decision-initial) for Yin.
I find the construction, the degree assertion, the derivation tests and both examples correct at their stated scopes.
I worked in isolation from proof development, with no proposer discussion, defense or earlier verdict on this Claim.
I formed my findings from the fixed text, the [A0003 v3 contract](../../tasks/Yin_T_A0003_v3.md#contract) and the mathematical inputs before inspecting the selected dependency decisions and their review coverage.

### Realizing the opposite residues

The summed trace makes ranks additive on block sums.
Bordering a rational matrix as in C1985 adds the integer size of an invertible block, so a rational realization suffices for membership in the residue monoid.
In \(J*\mathbb Z\) with \(J\) nontrivial, the cyclic factor contributes zero residues by Laurent minors and meets the size hypothesis of C1985 (5).
After removing the integer part of a rank by the rational Gram projection there, apply (5) with \(C\) the zero matrix of width one.
This gives a single column of the remaining rank \(u<1\).
Applying the same argument to its adjoint gives a scalar of rank \(u\).
Zero is allowed, and for trivial \(J\) the cyclic group alone suffices.

After positive denominator clearing, the coefficient of \(X^\alpha\) in \(P\) is the integer \(N^{d-|\alpha|}(\partial^\alpha f)(b/N)/\alpha!\).
As \(b/N\to r\), all the linear coefficients have a common positive lower bound times \(N^{d-1}\).
For \(d\ge2\) the total cost in any coordinate of absorbing all negative nonlinear terms is \(O(N^{d-2})\).
For \(d=1\) the positive integral linear coefficients already suffice.
This leaves the separate copies required by (5).

The scalar operation on \(x_i^*x_i\) is \(t\mapsto t/(1+t)\), with kernel unchanged and only an ordinary affiliated unit inverted.
Taking adjoints preserves the division closure, and subgroup inclusion preserves these operations by the copies of the regular representation on right cosets.
In a block with \(l\) variables, even repeated occurrences use distinct factors.
If \(k\) variables are positive, the \(B_h\) have exactly \(\min(k,l-1)=k-\mathbf1_{\{k=l\}}\) positive entries in their joint scalar representation.
The expected count is \(\sum_i\alpha_i u_i-u^\alpha\) by the product trace.
The full product realizes \(u^\alpha\) separately.
Block sums reuse the same \(d\) factors, with no independence needed between blocks.

The integer \(-P(0)\) is therefore the rank of an actual block sum.
Deleting one designated block at a time gives \([-u_i]\), also when \(u_i=0\) or only a zero rank remains.
Adding \((N-1)[r_i]\) gives \([-r_i]\) because \([u_i]=N[r_i]\).
For \(H=J*\mathbb Z\) the indicated copy of \(J\) preserves the matrix rank, so C1985 (4) applies in \(H^d*\mathbb Z\).
Free product normal form and the coordinatewise power rule for direct products preserve torsion-freeness in this construction.

Separability gives a choice of sign for the minimal polynomial at the specified root alone.
For an irrational algebraic \(r\), on a neighborhood with fixed \(b\) the resulting polynomial can be written
\[
  p(t)=P(Nt-b)-P(0)-(Nt-b)+(N-1)t .
\]
It satisfies \(p(r)+r=b-P(0)\).
The reserved linear term cancels the subtraction, leaving nondecreasing summands since \(\partial_i X^\alpha\le\alpha_i\) on the cube.
Conversely \(p(X)+X-c\) for integral \(c=p(r)+r\) has derivative at least one at \(r\) and vanishes there.
Thus degree at least \(d\) is necessary for \(d\ge2\), and a transcendental rank is excluded from such formulas.
This argument gives no lower bound for arbitrary group constructions.

### Differential relations and the order

Write \(F=F_J\).
For (7), the forward implication is the polynomial chain rule.
In reverse, coordinate derivations on a transcendence basis enlarged to one of \(F\) separate the differentials of the independent entries.
For a simple algebraic extension the prescribed derivative \(-p^\delta(\alpha)/p'(\alpha)\) annihilates the defining relation, hence its whole ideal under evaluation.
Separability and uniqueness give compatible extensions on all finite towers.
Clearing denominators in each remaining minimal polynomial multiplies the derivative in its own coordinate by a nonzero value, since the basis entries are algebraically independent.
The resulting gradients have an invertible diagonal block on the dependent coordinates.
Elimination and independence on the first coordinates prove spanning, including repeated ranks and the case of an empty basis.
The strictly positive orthant is open in the real coordinates, so rational approximation of the combining coefficients preserves positivity while the new polynomial still vanishes exactly.

If \(r+s\) is integral then \(dr=-ds\), and \(X+Y-(r+s)\) supplies the relation.
Conversely \(-dr\in C\) yields the positive relation with first coefficient one, even if \(dr=0\) and no other term is needed.
Applying (7) and (2) gives the opposite residue in the direct power, and (3) returns it to \(J\).

The lineality space \(W\) is closed under both signs and nonnegative \(F\)-linear combinations.
For \(a,b\in C\) with \(a+b\in W\), the identity \(-a=b-(a+b)\in C\) and its counterpart for \(b\) prove pointedness in the quotient.
Unions along chains preserve pointedness.
In a maximal such cone, adjoining a new ray outside both signs would preserve pointedness since an opposite pair using that ray with positive total coefficient would put its negative in the old cone.
This proves totality.
The quotient map composed with \(d\) gives one derivation detecting every missing residue, while every nonnegative derivation kills \(W\).
For each such derivation the field of constants is relatively algebraically closed in \(F\), by the quotient rule and differentiation of separable equations.
Since the rank differentials span, absence of nonzero nonnegative derivations is equivalent to the subgroup condition.
C1985 gives the closure criterion on the free extension and the additional integer-rank condition on \(J\).
For trivial \(J\) both equalities hold directly by scalar and Laurent rational functions.

### Real values and the examples

A real convex dependence giving zero on a finite positive list would, on its positive support, admit an \(F\)-solution with strictly positive weights.
Indeed the affine equations including normalization have coefficients in \(F\), and rational approximation of the free parameters in row reduction preserves the strict inequalities.
This contradicts positivity in the ordered quotient.
The nearest point \(z\) of the real convex hull to zero therefore satisfies \(\langle z,v\rangle\ge\|z\|^2>0\) for every listed vector \(v\), by the one-sided derivative along the segment.
Extension from the span gives the required functional, killing all available opposites through the quotient.

In finite transcendence degree the quotient has finite dimension.
If nonzero, its real coefficient sphere admits the closed hemisphere argument by normalizing the finite-list functionals.
A unit coefficient vector cannot vanish on a spanning family, though strict positivity at every missing rank need not follow from compactness.
In transcendence degree one a transcendental rank exists since the ranks generate the field.
Prescribing derivative one on this rank determines the coordinate derivation.
Every real derivation is a multiple of it, and nonnegativity on the chosen rank forces any nonzero multiplier to be positive.
A negative derivative elsewhere therefore excludes all such multiples, exactly as asserted.

For the restricted sum, every finite group-ring input belongs to a nonempty finite subproduct.
One factor \(B*\mathbb Z\) has the required sizes and the others form an allowed \(K\) of C2009, including the empty product.
Its rank realization and comparison give scalar compression as above, and (4) there covers integer-rank kernels.
The inclusions preserve the witnesses and projections, and partitioning coordinates embeds every finite power.
For the universal group in C413, each finite power of its free cyclic extension is finitely presented and torsion-free, hence embeds by the stated universality.
Right cosets preserve the trace at the identity, which suffices for (3) without fixing the original subgroup.

### Sources and limits

I found the source coverage adequate at these uses.
I checked the selected statements, relevant arguments and independent findings [R1952](Yin_R_A1952_v1.md#finding), [R1976](Yin_R_A1976_v1.md#finding), [R355](Yin_R_A0355_v1.md#conjugacy-orbit) and [R1007](Yin_R_A1007_v1.md#finding) at the interfaces below.
I used R355's check of Chiodo, arXiv v4, Theorem 3.9, p. 6, without a fresh audit of the external proof.
The [basis argument in C1048](../../claims/Yin_C_A1048_v1.md#the-algebraic-span) applies here by the explicit extension calculation, independently of the field of definition of coefficient loci.
The comparison with C429 (8) and its [tensor realization](../../claims/Yin_C_A0429_v1.md#recovery-at-every-algebraic-nullity), covered by [R371](Yin_R_A0371_v1.md#recovery-in-overgroups), identifies the earlier degree elevation and threshold method.
The present estimate follows directly from (5)–(6).
The review establishes neither descent of kernel projections from arbitrary overgroups nor complete deletion in A0003.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2011 v1 statement](../../claims/Yin_C_A2011_v1.md#statement) | All hypotheses and conclusions, including the degree restriction, simultaneous ordered derivation, real directions, closure criteria and both examples. |
| [Finding](#finding) | [C2011 v1 argument](../../claims/Yin_C_A2011_v1.md#argument) | Whole argument through (5)–(8), rank realizations, both directions of the tests, real separation, finite transcendence degree and the one-dimensional sign test. |
| [Finding](#finding) | [C1985 v1](../../claims/Yin_C_A1985_v1.md#decision-reviewed-free-factor-residues) | Schur residues, free product monoid, rational rank reduction and compression, kernel criterion (4) and both closure tests. |
| [Finding](#finding) | [C2009 v1](../../claims/Yin_C_A2009_v1.md#decision-reviewed-direct-comparison) | Finite products of the allowed free products, rational ranks and comparison (5), integer-rank projections by (4). |
| [Finding](#finding) | [C413 v1](../../claims/Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | Existence of the finitely presented torsion-free universal group and applicability to each finite power of its free cyclic extension. |
| [Finding](#finding) | [C1048 v1](../../claims/Yin_C_A1048_v1.md#decision-reviewed-scalar-differentials) | Separability and extension of coordinate derivatives for differential independence, applied here to the field generated by ranks. |
| [Finding](#finding) | [C429 v1](../../claims/Yin_C_A0429_v1.md#positive-integer-combinations-of-binomial-tails) | Historical comparison with the elevated positive Bernstein coefficients and binomial tails in (8) only. |
| [Finding](#finding) | [C429 v1 tensor copies](../../claims/Yin_C_A0429_v1.md#recovery-at-every-algebraic-nullity) | Comparison with threshold events in the earlier one-variable construction. |

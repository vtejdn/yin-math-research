---
author: Yin
---

# Square selections of nonnegative logarithm for every pair of translates of the cubic templates

For Yin on [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions) on 1 January 2027 UTC, agent-S found the square selections in both orientations and the application to a relative volume on one table.
I checked the selections, made explicit the free subgroups supplying the commutators and obtained uniform power bounds at zero and a comparison with conjugation by the original positive matrix.
The result concerns the actual unmodified [templates of C2930](Yin_C_A2930_v1.md#templates).

## Statement

### Two ordinary translates

Use all the notation and hypotheses of C2930.
Use left convolution and the summed regular trace \(\mathrm t\).
For \(Z=Y\) or \(Y^*\) and **any** \(s\ne e\) in the four-generator group \(\Delta\), the stack
\[
                            A_s=\binom{Z}{Zs}
\]
has a selection \(B_s\) of \(m\) rows satisfying
\[
       B_s\text{ injective},\qquad \mathcal P(B_s)\ge0,\qquad
       \mathrm t\mathbf1_{[0,t]}(|B_s|)\le C_0 t^\alpha
                                       \quad(0<t\le1),                \tag{1}
\]
with \(C_0<\infty,\ \alpha>0\) depending only on the template.
The row choice may depend on \(s\).
No torsion restriction on the original input is needed.
In particular \(A_s^* A_s\) has nonnegative full logarithm, counting any kernel as minus infinity.
Right multiplication on the domain by one group element gives the same assertions for any two distinct translates of \(Z\).

Put \(M=(Z^*Z+\pi_{\ker Z})^{1/2}\).
Then in the notation of [C1312 (1)](Yin_C_A1312_v1.md#rows-columns-and-parts),
\[
                         L(MsM^{-1}, Z^\dagger)\le C_1 m              \tag{2}
\]
for an absolute \(C_1\).
Here \(L\) integrates the absolute difference of the two tail functions above \(e^r\) on \(0\le r<\infty\), without subtracting infinite integrals.
This comparison holds at the given size and for every such element, without a minimality condition.

### The two generators used for the tests

For \(t=a\) or \(b_1\) and \(s\notin\langle t\rangle\) the elements \(t,s^{-1}t s\) freely generate.
In particular both \(ts-st\) and \(t^{-1}s-st^{-1}\) are injective with logarithm zero.
The selections and (2) do not give a lower estimate for \(Z\) itself.
The two original torsion-free questions remain equivalent to their restrictions to the templates even with (1)–(2) required, and the example of C2930 with torsion still diverges at one input.

## Argument

### Commutators

Work in the [amalgam of C2929](Yin_C_A2929_v1.md#generators-in-an-amalgam).
For \(t=a,b_1\), every nonzero power of \(t\) fixes just the vertex of \(F(a,b_1)\), since no conjugate of the edge subgroup in that free group contains such a power by the proper subalphabet calculation there.
If \(s\) lies in the same vertex group and is not a power of \(t\), strip its initial and terminal powers of \(t\).
The remaining word starts and ends with the other letter or its inverse, so nonempty reduced alternating products from the two cyclic subgroups are nonidentity.
If \(s\) lies outside the vertex group, the two cyclic groups fix different vertices \(P,Q\) and each nonidentity member fixes just the indicated vertex.
For a cyclically reduced alternating word, concatenate translates of the segment between \(P,Q\), acting alternately at the two ends.
At each join the two incident edges are different because the nontrivial syllable fixing that vertex cannot fix the other endpoint of an incident edge.
Explicitly for an alternating product \(v_1 u_1\cdots v_l u_l\) with \(v_i\) fixing \(Q\), \(u_i\) fixing \(P\), the path runs from \(P\) through \(Q,v_1 P,v_1 u_1 Q,\ldots,v_1 u_1\cdots v_l P\).
Its endpoint is the image of \(P\) by that product and the path has no backtracking, so the product is nonidentity.
A single syllable is already nonidentity, proving freeness.
Each displayed difference is therefore a unitary times a binomial in an infinite-order element.
The circle calculation of C2426 gives the assertion.

### Selecting the rows

Use the notation of [the last replacement](Yin_C_A2930_v1.md#a-last-replacement-with-two-primitive-polynomials) and [the two eliminations](Yin_C_A2930_v1.md#two-polynomial-eliminations).
The multigraph before the last replacement has matrix \(A_1\) of size \(m_1\).
Each of its \(3m_1\) edges with label \(\ell\) from column \(j_0\) to row \(i_0\) has its own block \(D=D_g(a)=D_0+a E\) inside \(Y\).
Here \(E\) has determinant \(\pm1\) because the marked edges have a unique perfect matching.
The ports are row \(i\) and column \(j\) in the block.
The equations for that block, with old variables \(x\) and its private variables \(w\), are
\[
           D w+e_i x_{j_0}\quad\text{for }Y,\qquad
           D^* w+e_j\ell^{-1}x_{i_0}\quad\text{for }Y^* .
\]
Write \(q=\det D,\ p=(\operatorname{adj}D)_{ji}\).
For a nonzero integral Laurent polynomial \(f\) in \(a\), write \(l(f)\) for its circle logarithm, finite and nonnegative by C2426.
Both \(p,q\) are nonzero.
Eliminations below are in the logarithmic ring of C513, as in [C2930](Yin_C_A2930_v1.md#the-logarithm-including-arbitrary-kernels).
An invertible pivot in this ring contributes its full logarithm, as the two eliminating block shears have logarithm zero.

#### Elements outside the cyclic subgroup of the first letter

Keep all private block rows of \(Z\).
For \(Z=Y\) choose one edge per old column.
For \(Z=Y^*\) choose one **identity** edge per old row.
Such edges exist because the initial canceling identity edges cover the rows and splitting replaces removed terms by an identity incidence up to sign.
Each new defining row has its own identity incidence.
Paths for signed identity edges use only identities, internal rows have identity pivots, and every row in the five by five completion has an identity term.

In each chosen private block add a single row of \(Zs\) and subtract \(s\) times the corresponding retained row of \(Z\).
For \(Y\) the resulting row is one row of \((a s-s a)Ew\).
After eliminating \(D\) it gives, up to sign, a pivot
\[
                     (a s-s a)\, f(a)/q(a)
\]
on \(x_{j_0}\), where \(f\) is the corresponding component of \(E\operatorname{adj}(D)e_i\).
Choose a nonzero component, possible by invertibility over the rational function field.
For \(Y^*\) the identity edge cancels the old variable before elimination.
Use the same argument with \(a^{-1},E^*,D^*,e_j\).
The \(m_1\) extra pivots each have logarithm at least \(-l(q)\), and the \(3m_1\) private blocks each contribute \(l(q)\).
This proves the assertion in this case.

#### Nonidentity powers of the first letter

Now \(s=a^r\) with \(r\ne0\).
Use the \(k_0\) original rows and columns before the degree splittings of [C2930](Yin_C_A2930_v1.md#signed-occurrences-and-positive-paths).
For \(Y\) mark one original slot occurrence per original column and for \(Y^*\) one per original row.
Every slot has a prescribed positive word containing \(b_1\) after its first letter, since it is a product of three words each containing every letter in [C2929](Yin_C_A2929_v1.md#marking-and-lengths).
Choose such a letter on each marked path.
By the placement at odd positions this gives an internal edge with equation \(y_i+b_1 y_{i+1}\) before completion, with both variables internal.
Here the indices are local to the path.
In the adjoint the reversed edge has label \(b_1^{-1}\).
The two commutator coefficients \(b_1^{\pm1}s-s b_1^{\pm1}\) have logarithm zero by freeness.

In each orientation keep all rows of \(Z\) except the \(k_0\) original rows in that orientation, so in the adjoint these omissions correspond to the original columns.
Use the following \(k_0\) additional rows.

* For \(Y\) take the rows of \(Ys\) at the marked internal equations and subtract \(s\) times their retained rows of \(Y\).
  Eliminating the last private blocks gives the retained old rows of \(-A_1(p/q)\), together with the marked rows of \(-(A_1 s-s A_1)(p/q)\).
  Indeed \(D\) and the incoming column attachment commute with \(s\).
  The common right factor \(p/q\) on all \(m_1\) columns contributes \(m_1(l(p)-l(q))\).
* For \(Y^*\) take one row of \(Y^*s\) at port \(j\) in the private block of each marked edge and subtract \(s\) times the corresponding retained row.
  Since \(D^*\) commutes with \(s\), this leaves exactly \((b_1^{-1}s-s b_1^{-1})x_{i_0}\) on the old row variable of that edge.
  The other retained old equations after elimination are the corresponding rows of \(-(p/q)^* A_1^*\).
  The left factors contribute \((m_1-k_0)(l(p)-l(q))\).

In both cases the \(3m_1 l(q)\) from the private blocks covers any negative contribution.
Eliminate the remaining [five by five completion blocks](Yin_C_A2930_v1.md#degree-completion-at-every-prime).
Their logarithms are zero and their first inverse entries vanish.
Thus their effects on ordinary retained rows vanish.
In the first orientation the marked commutator row can also have a coefficient on the first private variable of such a block.
It disappears for the same reason, since its forcing enters only at the first row.
The only remaining extra equations in either orientation multiply the variable at the marked internal edge by its commutator coefficient.

For clarity, eliminate all internal path equations, whose pivots are one.
They express the tested variable as a signed group multiple of the endpoint column variable, or of the endpoint row variable in the adjoint, by following the path towards that endpoint.
Now eliminate the split equations in reverse order of introduction, as in [C1483](Yin_C_A1483_v1.md#sparse-signed-equations-and-positive-paths).
All these defining rows are retained.
In the first orientation a row split moves terms without changing their column variable.
A column split can only replace that variable by a signed duplicate with a defining equality.
The corresponding statements in the adjoint exchange row and column.
Thus the marked occurrences still give one pivot per original variable, each a commutator coefficient times a signed group element.
All these pivots have full logarithm zero.
This completes the square selection argument.

### Uniform tails and comparison with the inverse

In either elimination the only unbounded factors needed for the inverse of the selection are of the following two forms.

* One can have inverses of nonzero Laurent polynomials in \(a\), from the two fixed blocks, their adjoints or the chosen nonzero components.
* One can have inverses of group binomials from the commutators above.

Indeed, along with permutations and elementary additions one uses the adjugate formula for each polynomial block, the indicated scalar factors on rows or columns and the inverse of each last pivot.
These operations and the reverse substitutions give finite sums and products in those factors and uniformly bounded entries.
The number of operations and the sizes are bounded in terms of the template.
The Laurent polynomials are from a fixed finite set and the binomials, after multiplication by group elements, are all \(1-h\) for elements \(h\) of infinite order.
For each inverse on this list the spectral trace of absolute values above \(L\) is at most \(c L^{-\beta}\) for \(L\ge1\) and fixed \(c,\beta>0\).
Indeed the law of each infinite-order element used here is uniform on the circle, and near each zero the modulus of the polynomial is bounded below by a positive constant times the distance to that zero raised to its multiplicity.
Off neighborhoods of those finitely many zeros there is a positive minimum.

By the [threshold comparisons in C1311](Yin_C_A1311_v1.md#elementary-comparisons-and-minimality), sums preserve a power bound by taking two thresholds \(L/2\) and products by taking two thresholds \(\sqrt L\).
For \(1\le L\le 2\) one can always use the source dimension as a bound.
Thus \(B_s^{-1}\) has a power bound uniform over these choices.
The use of the threshold \(1/(2t)\) for \(t\le1/2\), and the trivial bound for \(t>1/2\), prove the last part of (1).

For the comparison write \(J(U)=\mathrm t\log^+|U|\), with the integrand zero at zero, and let \(E(U,V)\) be the integral of the positive part of the tail difference as in [C1312 (4)](Yin_C_A1312_v1.md#comparing-without-a-change-of-scale).
Both \(Z\) and \(M\) have norm at most three.
Since \(\|B_s\|\le3\sqrt2\) and \(\mathcal P(B_s)\ge0\), we have
\[
           J(B_s^{-1})=J(B_s)-\mathcal P(B_s)\le m\log(3\sqrt2).
\]
The tails of \(M^{-1}\) above \(e^r,\ r\ge0\), are exactly those of \(Z^\dagger\), since the extra unit singular values are not counted.
Put \(U=MsM^{-1}\) in the affiliated algebra and \(V=ZM^{-1}\), a contraction.
Let \(P_s\) extract the selected rows.
Then
\[
              M^{-1}=B_s^{-1}P_s
                   \begin{pmatrix} V&0\\0&V\end{pmatrix}
                   \begin{pmatrix} I&0\\0&U\end{pmatrix}
                   \binom I I .
\]
The middle block with \(I,U\) has the tails of \(U\).
The rightmost column costs \(m\log\sqrt2\) in \(J\).
Thus the product comparison C1312 (4) gives
\[
              E(M^{-1},U)\le m\log6,\qquad
              E(U,M^{-1})\le m\log3 .
\]
The second inequality uses just \(U=(Ms) M^{-1}\).
This proves (2) with \(C_1=\log18\), even if both positive logarithms are infinite.

### Application to the volume difference

Use the group \(H\) and element \(\zeta\) of [C2951](Yin_C_A2951_v1.md#a-fixed-table-of-products), distinct from the notation for the positive matrix in C2930.
For an arbitrary input \(B_0\) over \(G\) of size \(k\) and total absolute coefficient sum at most \(b\), restrict to its support subgroup and take the direct product with \(H\).
Keep this group in C2930 by increasing the budget to \(b'=b+h\), where \(h\) is the length of one fixed generating list of \(H\) including \(\zeta\).
The unused slots and the extra marks are allowed by [C2930](Yin_C_A2930_v1.md#finite-vectors-and-common-input-slots).
In particular \(s=\zeta\) is represented by a fixed positive word for each choice of template data.
Taking \(Y\) as in C2930, (1) gives C2951 (5) and hence its limit (8) on the connected cubic covers with the complete four-letter action, for which \(R\le10\).
Use sequences with the transport and rank errors tending to zero, taking the limit in regularization for each fixed input as in that formula.
No assumption on the kernel is needed.
If sequences as in C2951 (8) achieve \(\liminf d_n\le E\) uniformly for this template, [C2930 (1)](Yin_C_A2930_v1.md#templates) gives
\[
                \mathcal P_G(B_0)
            \ge-\tfrac12\big(m(E+\tfrac12\log 2)+C(k,b',N,g)\big).
\]
Here \(m=m(k,b',N,g)\) is computable, and one can fix \(N,g\) in advance.
Conversely a lower bound at size \(m\) and coefficient sum \(3m\) bounds all these errors by C2951 (7).
These implications preserve the two original quantifiers separately.
Using [C1114](Yin_C_A1114_v1.md#statement) as input still gives divergence, despite the sign for every pair of distinct translates in both orientations.

## Current assessment

[Selected decision](#decision-reviewed-square-selections)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-01T20:29 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two orientations and all nonidentity elements for the original templates of C2930, including torsion, and the comparison of the positive tail integrals. |
| argument | [Argument](#argument) | Free pairs in the amalgam, square elimination with a nonnegative logarithm, uniform power bounds and the application to a prescribed multiplication table. |
| dependency | [C2930](Yin_C_A2930_v1.md#decision-reviewed-cubic-template) | Original cubic templates, algebraic eliminations and transfer of size and logarithm. |
| dependency | [C2929](Yin_C_A2929_v1.md#decision-reviewed-positive-alphabet) | Exponent and conjugacy conditions in the amalgam of the four letters. |
| dependency | [C1483](Yin_C_A1483_v1.md#decision-reviewed-cubic-covers) | Splitting high degrees and retaining the defining equations of the new variables. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Multiplicativity and elimination in the logarithmic ring. |
| dependency | [C2426](Yin_C_A2426_v1.md#decision-reviewed-torus-laws) | Circle integrals of the binomials and Laurent polynomials. |
| dependency | [C1311](Yin_C_A1311_v1.md#decision-reviewed-coset-minimality) | Elementary comparisons of tails for sums and products. |
| dependency | [C1312](Yin_C_A1312_v1.md#decision-reviewed-minimal-tails) | Directed integral comparison under two-sided multiplication. |
| dependency | [C2951](Yin_C_A2951_v1.md#decision-reviewed-relative-index) | The fixed table, the exact limit and the upper bound on the error. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Single divergent input when torsion is allowed. |

### Decision reviewed-square-selections

| Field | Value |
| --- | --- |
| date | 2027-01-01T20:37 |
| status | proved |
| reason | The fixed vertices in the actual amalgam give free pairs for the required commutators. The two row selections contribute only nonnegative total logarithms and their inverse expressions give uniform power bounds. R2943 independently checks both orientations, the directed tail comparison and the application to C2951. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two orientations and all nonidentity elements for the original templates of C2930, including torsion, and the comparison of the positive tail integrals. |
| argument | [Argument](#argument) | Free pairs in the amalgam, square elimination with a nonnegative logarithm, uniform power bounds and the application to a prescribed multiplication table. |
| dependency | [C2930](Yin_C_A2930_v1.md#decision-reviewed-cubic-template) | Original cubic templates, algebraic eliminations and transfer of size and logarithm. |
| dependency | [C2929](Yin_C_A2929_v1.md#decision-reviewed-positive-alphabet) | Exponent and conjugacy conditions in the amalgam of the four letters. |
| dependency | [C1483](Yin_C_A1483_v1.md#decision-reviewed-cubic-covers) | Splitting high degrees and retaining the defining equations of the new variables. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Multiplicativity and elimination in the logarithmic ring. |
| dependency | [C2426](Yin_C_A2426_v1.md#decision-reviewed-torus-laws) | Circle integrals of the binomials and Laurent polynomials. |
| dependency | [C1311](Yin_C_A1311_v1.md#decision-reviewed-coset-minimality) | Elementary comparisons of tails for sums and products. |
| dependency | [C1312](Yin_C_A1312_v1.md#decision-reviewed-minimal-tails) | Directed integral comparison under two-sided multiplication. |
| dependency | [C2951](Yin_C_A2951_v1.md#decision-reviewed-relative-index) | The fixed table, the exact limit and the upper bound on the error. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Single divergent input when torsion is allowed. |
| review | [R2943](../audits/reviews/Yin_R_A2943_v1.md#finding) | Independent review of the full statement and argument in the groups constructed in C2930, including torsion, constants and quantifiers. |

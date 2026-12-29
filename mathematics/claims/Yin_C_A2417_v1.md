---
author: Yin
---

# An extreme rank whose rational stalk is the free algebra itself

The question about rational stalks in [A0009 v6](../tasks/Yin_T_A0009_v6.md#flexible-working-milestones) has a particularly strong answer at a single point for free algebras.
On 29 December 2026 UTC I tested [the choice of spectral observations in S116](../strategies/Yin_S_A0116.md#route) by asking whether one can detect *all* matrix poles at an extreme rank.
A convex combination of countably many distinct witnesses with positive weights detects the chosen poles but loses extremality.
We can keep them while making the image dense in a completion of full matrix algebras.

## Statement

### Detecting invertibility

Let \(k\) be any field.
Let \(I\) be a set of at least two letters and \(S\subseteq I\).
Take the unital free associative \(k\)-algebra on \(I\) with two-sided inverses adjoined for the letters in \(S\), denoted by \(R\).
This includes both \(k\langle I\rangle\) and \(kF_I\).
A word is reduced using just the specified inverse pairs.
These words are a basis, since their span inside \(kF_I\) has the prescribed universal property by word substitution.

Use normalized Sylvester matrix ranks \(P(R)\) with pointwise convergence.
Call a rank faithful if it is positive on every nonzero element.
Call a square matrix of size \(l\) full **at a rank** if its rank there is \(l\).
A family tests invertibility if each square matrix full at every member is invertible over \(R\).
Use the rational stalk \(U_\rho(R)\) of [C844](Yin_C_A0844_v1.md#ranks-and-rational-charts), obtained by inverting full square matrices at \(\rho\) and removing rank zero.

1. For at most countable \(I\), given **any countable list** of noninvertible square matrices over \(R\), there is a faithful extreme rank \(\rho\) at which *none* of these matrices is full.
   It can be taken from an embedding with dense image in the completion, in normalized rank distance, of a sequence of full matrix algebras over \(k\) with diagonal repetition embeddings.
2. For arbitrary \(I\), the least cardinality of a family of faithful extreme ranks testing invertibility is
   \[
        \begin{cases}
           1 & k\text{ countable, including finite},\\
           |k| & k\text{ uncountable}.
        \end{cases}
   \]
   Even families of arbitrary normalized ranks need at least this cardinality.
3. For infinite \(I\) and **any** \(\sigma\in P(R)\), there are extreme ranks \(\rho\) arbitrarily close to \(\sigma\) such that, on each finitely generated subalgebra, the restriction of \(\rho\) is a convex combination with the restriction of \(\sigma\) of strictly positive weight.
   The weight may depend on the subalgebra.
   In particular every nonnegative continuous affine function on \(P(R)\) depending affinely on finitely many matrix values which is positive at \(\sigma\) stays positive at \(\rho\).
   Together with finite dimensional tests this gives the countable-list conclusion of part 1 for arbitrary \(I\), without the assertion about a dense embedding.

In particular the common reflection \(V(R)\) in [C2409](Yin_C_A2409_v1.md#a-point-that-sees-the-entire-space) is \(R\) itself.
The canonical map \(R\to U_\rho(R)\) is an isomorphism for some extreme rank exactly when \(k\) is countable.
This concerns full square matrices, a different condition from testing the whole cone of nonnegative continuous affine functions on the compact convex rank space.
In the group case over \(\mathbb Q\) such a point cannot come from a tracial unitary representation with the group involution.
For any generator \(a\), the nonunit \(a-2\) must have rank below one, whereas for a unitary \(a\) it has a bounded inverse by the geometric series.

## Argument

### Finite witnesses

A square matrix \(M\) with no left inverse admits a nonzero solution of \(Mv=0\) in some left module.
Use one generator per input and the rows of \(M\) as relations.
If every generator vanished, the row span on the left would contain the standard basis.
Record the finitely many vectors visited starting at the entries of \(v\) and applying the words in the entries of the matrix, including all intermediate vectors, in order from right to left.
In their finite dimensional \(k\)-span the steps for each letter prescribe part of its linear map.
For an inverse step prescribe the forward map by reversing that step.
These prescriptions are consistent because they come from the module.
For a required unit they give an injection on the specified subspace, which extends to an automorphism of the span.
For other letters extend linearly.
This gives a finite dimensional representation with singular \(M\).

If \(M\) had a left inverse but no right inverse, transposing and reversing all words by the anti-automorphism fixing the letters would give a matrix with a right inverse but no left inverse.
This contradicts the preceding finite dimensional test.
Thus every noninvertible square matrix has the stated witness.
For a nonempty finite list of distinct reduced words there is also a finite dimensional test with a vector on which their values are linearly independent.
Use the same procedure with the vector \(1\) in the left regular module.
Both tests can be made in every sufficiently large dimension by adding copies of the representation sending every letter to \(1\).

### Observing a witness from outside its trajectories

Take a finite set of \(r\ge2\) letters including those of a single test, either singularity or independence.
There is a witness on a finite dimensional \(k\)-space \(W\) with one additional property.
For the span \(J\) of **all** the recorded vectors, there is a linear map \(K_W:W\to W'\) to a finite dimensional \(k\)-space such that
\[
      K_W(J)=0,\qquad
      \bigcap_{w}\ker\big(K_W w(A_1,\ldots,A_r)\big)=0 .
 \tag{1}
\]
Here \(A_i\) are the actions and \(w\) runs through ordinary words without inverses, including the empty word.

Choose \(d>2\) large enough for the finite test and larger than the number of recorded vectors, bounded in advance by the lengths and number of words and the input size.
We first construct the matrices over an extension field with transcendence degree of their entries at least \(rd^2-1\) over \(k\).
Start with \(r\) generic \(d\)-by-\(d\) matrices.
For independence use the first basis vector.
The test holds at the generic matrices, since one can choose this basis vector in a witness by change of basis and some minor is then nonzero.
For singularity the determinant of the evaluated matrix is a rational function with denominators products of determinants of required units.
If it is identically zero the generic matrices work.
Otherwise an irreducible factor of the numerator vanishes at a witness with all denominators nonzero.
Pass to the fraction field modulo that factor.
No required determinant becomes zero there.
All variables except one occurring with positive degree in the factor remain algebraically independent.
That last variable becomes algebraic.

Even over the algebraic closure of the resulting field, these matrices have no nonzero proper common invariant subspace.
Indeed, for one of dimension \(s\), use a basis with an identity minor and complete by standard coordinate columns.
The basis costs at most \(s(d-s)\) parameters.
The matrices in that basis have a common zero block and use at most
\[
                        rd^2-rs(d-s)
\]
parameters.
Together they would give transcendence degree at most \(rd^2-(r-1)s(d-s)<rd^2-1\).

Use the witnessing vector or any nonzero solution tuple and take a nonzero row \(h\) killing every visited vector.
The rows \(hw(A_1,\ldots,A_r)\) span the dual, since their common kernel is invariant.
Choose \(d\) independent ones.
All the data now needed are finitely many polynomial equations and nonvanishings, with inverse matrices included as variables.
These specify a nonzero solution or a nonzero minor for the word test, vanishing on the recorded vectors, the row determinant and the required inverses.
Take the \(k\)-algebra generated by their entries and the reciprocals of the nonvanishings, and pass to a maximal residue field.
This is a finite extension by the [weak Nullstellensatz](../audits/literature/The26b/Yin_U002.md#residue-fields-of-finite-type-algebras).
Restrict scalars to \(k\), using \(h\) as \(K_W\) with target that extension.
The chosen rows separate vectors, which gives (1).

### Joining many old copies without losing the next test

We prove part 1.
Enumerate the proposed singularity tests together with independence tests on increasing finite sets exhausting all reduced words.
Use finitely many letters at each step, increasing to all letters and always including a distinguished first and second letter.
All unused letters act by the identity.
Call the first two matrices \(A,B\).
At a stage on \(V=k^d\), maintain a nonzero idempotent \(P=p(A)\), for a polynomial over \(k\), such that
\[
             A,\quad B-PBP,\quad\text{the remaining matrices}
 \tag{2}
\]
generate \(\operatorname{End}_k(V)\) as a unital \(k\)-algebra, with no inverses required in the generation.
Start with \(d=1\), all matrices and \(P\) equal to \(1\).

At the next stage take a witness as in (1) on \(W\).
Use the space
\[
        E\oplus L,\qquad
        E=V_1\oplus\cdots\oplus V_m\oplus W\oplus T\oplus D ,
 \tag{3}
\]
where the \(V_i\) are copies of \(V\).
The positive integer \(m\) can be arbitrarily large.
The additional dimensions are fixed independently of \(m\).
Use the old actions on each copy and the new witness on \(W\) for the diagonal blocks.
Except for the second letter, all actions are block diagonal, with identities on \(T,D,L\) except as follows.

* On \(T\) use the companion matrix of a new monic irreducible polynomial for the first letter.
  On \(L\) use the companion matrix \(A_L\) of a high power of a different new monic irreducible.
  Avoid factors of the two first-letter characteristic polynomials on \(V,W\) and also \(t,t-1\).
  Such polynomials exist over every field by factoring one plus a product.
  Thus both new actions are invertible and the projections onto \(T,L\) are polynomials in the new first matrix \(A'\) by the Chinese remainder theorem.
  Use the projection onto \(T\) as \(P'\).
* Choose \(0\le\dim D<d\) to make \(e=\dim(W\oplus T\oplus D\oplus L)\) divisible by \(d\).
  The dimension of \(L\) can be chosen large enough in advance for every such padding.

For the second letter start on \(E\) with the diagonal actions \(B,B_W,I_T,I_D\), using \(B\) on each old copy.
Add \(P\) as subdiagonal map from each \(V_i\) to \(V_{i+1}\) and call the result \(B_E\).
There is a cyclic vector \(u\) for \(A_L\) and a cyclic row \(f\) with \(f(u)=0\).
Take the first vector of a cyclic basis and the last coordinate row in that basis.
The successive translates of the row are independent by testing against that basis in reverse order.

Split \(L=L_1\oplus L_2\) with \(u\in L_2\subseteq\ker f\), taking both spaces sufficiently large for the following choices.
Use
\[
              B'=\begin{pmatrix} B_E&H\\ K&I_L+uf\end{pmatrix}.
 \tag{4}
\]
Let \(H\) vanish on \(L_2\) and map \(L_1\) onto \(V_1\oplus W\oplus T\oplus D\).
Let \(K\) vanish on the earlier copies \(V_i\) for \(i<m\).
On \(V_m,W,T,D\) use the identity, \(K_W\), and the last two identities, with the targets embedded in separate summands of \(L_2\).
When the second letter must be invertible, \(B_E\) is invertible by its triangular form.
The Schur complement is the identity plus a map into \(L_2\) vanishing on \(L_2\).
Hence \(B'\) is then invertible.
All recorded vectors in \(W\) follow exactly the prescribed steps because \(K_W\) kills them.
For inverse steps this follows by checking the forward step at the other end.

To check (2) at the new stage use \(B'-P'B'P'\).
The only change to (4) is deletion of the \(T,T\) diagonal block.
The two projections onto \(L,E\) are available.
In the \(L\) corner the algebra contains \(A_L\) and \(uf\), hence all rank one maps by cyclicity on both sides.
It also has both off-diagonal blocks \(H,K\).

Write \(\mathcal E\) for the algebra generated by the compressed, corrected tuple on \(E\), with identity there.
On the old direct sum its restrictions contain the repeated diagonal action of \(\operatorname{End}_k(V)\).
Indeed, in this restriction correct the second matrix once more with the **old** polynomial \(p\) in the first.
This kills every subdiagonal block since \(P^3=P\), leaving the old tuple (2) diagonally repeated.
All compressed generators preserve the old sum and its complement in \(E\).
Consequently \(\mathcal E H(L)\) spans \(E\).
It contains the first copy and all of \(W,T,D\).
From each successive old copy, applying the second matrix and subtracting the component in that copy gives a nonzero subspace of the next by \(P\ne0\).
The repeated diagonal action fills that copy.
Dually, the rows of \(K\mathcal E\) span the dual of \(E\).
They start on the last copy, propagate backwards by the same argument, and on \(W\) they span by (1).
The rows on \(T,D\) are available separately.
Multiplying \(H\) and \(K\) by arbitrary rank one maps in the \(L\) corner and using \(\mathcal E\) thus gives both entire off-diagonal corners.
Their products fill the \(E\) corner, proving (2).

### Controlling the limit and its convex components

Number the initial stage by zero.
Write \(d_n\) for the dimension at stage \(n\), and \(\varepsilon_{n+1}=e/d_{n+1}\) in the step (3) from \(d=d_n\) to \(d_{n+1}=md_n+e\).
Use \(\varepsilon_0=1\).
Embed \(M_{d_n}(k)\) diagonally by repetition, placing \(m\) copies first.
Measure all ranks, even of block matrices, by ordinary rank divided by the current \(d_n\).
The embeddings preserve them.

* For each generator, the distance from the repeated old matrix to the new one is at most \(\varepsilon_n+2\varepsilon_{n+1}\).
  On the \(m\) copies the only change is the shift through \(P\), of relative rank at most \(\operatorname{rank}(P)/d_n\le\varepsilon_n\).
  The remaining changes are supported on the additional rows or columns.
  Inversion of invertible matrices preserves rank distance.
* For the tuple corrected using \(p\) from stage \(n\), the bound in this step improves to \(2\varepsilon_{n+1}\), since the entire old compression agrees.
  For this estimate use \(B'-p(A')B'p(A')\) on the new space, even though \(p(A')\) need not be idempotent on its additional summands.
* The test installed at stage \(n\ge1\) works independently on the first \(m-1\) old copies at stage \(n+1\).
  The visited vectors were in the witness summand of stage \(n\), killed by \(P\), and the new map to \(L\) uses only the last old copy.
  Again this checks inverse steps too.
  Thus the square matrix has normalized nullity at least \((m-1)/d_{n+1}\), or every nonzero linear combination of the tested words has normalized rank at least that much.
  In the latter case the \(m-1\) nonzero outputs have disjoint support.
  Require \(m\) large enough for this bound to be at least \(1/(2d_n)\).

For clarity fix at stage \(n\) polynomials in the corrected tuple giving the \(d_n^2\) matrix units by (2).
They also give expressions in the original letters using \(p\).
Every fixed polynomial matrix is Lipschitz for these distances, with a bound given by summing the lengths of its words over all entries, by telescoping products.
The same estimate applies with the specified inverses and is uniform in coefficients on fixed lists.
Take \(L_n\ge1\) bounding these constants for the matrix units both before and after expanding the correction, and for the current test, when present.
Choose \(m\) so large that also
\[
           \varepsilon_{n+1}\le\varepsilon_n/2,\qquad
           10 L_n\varepsilon_{n+1}<
              \min\{1/(4d_n),\ 2^{-n}/d_n^2\}.
 \tag{5}
\]
All choices on the right precede the choice of \(m\).

The union of full matrix rings has a metric completion in rank distance.
Addition and multiplication extend there by the sum bound on the two input errors for either operation.
Every matrix rank extends by the sum bound on entry errors and satisfies the rank axioms by continuity.
The generators and their required inverses have limits by the summable first bound, giving a homomorphism from \(R\).
After stage \(n+1\) the sum of all further distances for each letter is at most \(4\varepsilon_{n+1}\).
Thus each test retains rank or nullity at least \(1/(4d_n)\) by (5).
This gives faithfulness and the prescribed failures of fullness.
The matrix units of stage \(n\) differ from their final expressions by less than \(2^{-n}/d_n^2\), using the corrected estimate first and the expanded expressions thereafter.
Every element of the union can be taken at arbitrarily late stages and approximated there by a linear combination of the matrix units to error at most \(2^{-n}\) after substitution.
This proves density.

If the resulting rank had a proper convex decomposition, each component would be bounded above by a fixed multiple of this rank on all matrices.
It therefore extends to a normalized Sylvester rank on the completion, since rank differences are bounded by the rank of the difference and then by a sum of scalar distances times that multiple.
Every normalized rank restricts to ordinary normalized rank on each full matrix ring over \(k\).
Indeed the diagonal matrix units have equal rank by equivalence and their ranks sum to one by orthogonality, and elimination over \(k\) reduces every block matrix to that calculation.
Thus both components agree everywhere by continuity for the original metric.
This proves extremality.

### Infinite sets of letters

For part 3 fix \(\sigma\) and a countable sequence of distinct letters \(u_1,u_2,\ldots\).
Let \(R_n\) use all letters except \(u_j\) with \(j\ge n\), with the corresponding inverse conventions.
Thus \(R_1\) may contain all matrices in any given finite list, by choosing the sequence outside their support.
Set \(\rho_0=\sigma\).
For \(n\ge1\) let \(\rho_n\) equal
\[
                        (1-t_n)\rho_{n-1}+t_n\sigma
 \tag{6}
\]
on \(R_n\), where \(0<t_n<1\) and \(\sum_n t_n<\infty\).
To define \(\rho_n\) on the whole ring, take the greatest extension of this restriction by all the remaining letters as free **units**, and pull it back, forgetting some inverses if necessary.

By [C988, (1)](Yin_C_A0988_v1.md#testing-every-rational-threshold), for every matrix \(X\) with \(q\ge1\) columns over \(R_n\) and every \(l,h\ge1\), this gives
\[
         \rho_n\big(K_{X,l,h}(u_n)\big)=\min(lq,l\rho_n(X)+h).
 \tag{7}
\]
Here \(K\) stacks \(h\) rows of distinct powers \(u_n^{2^j}\) below the \(l\)-fold repeated block diagonal of \(X\).
It uses no inverse of \(u_n\), and the right side is an upper bound with **every** rank in place of \(\rho_n\).

The pointwise limit \(\rho\) exists since each matrix eventually uses only letters in \(R_n\) and subsequent differences are bounded by its column count times the mixing weights.
It equals \(\sigma\) on \(R_1\).
On \(R_n\) it has the form
\[
              b_n \rho_{n-1}+(1-b_n)\sigma,\qquad
              b_n=\prod_{j\ge n}(1-t_j)<1.
\]
Every finitely generated subalgebra occurs inside some \(R_n\).
In (7), with \(X,l,h\) fixed, the difference between the two sides with \(\rho\) replacing \(\rho_n\) tends to zero as \(n\to\infty\).
Indeed even the moving matrix belongs to \(R_{n+1}\) and its column count is constant.

In a proper convex decomposition of \(\rho\), apply the two upper bounds in (7) to the components.
If \(h/l>q-\rho(X)\), the gap from \(lq\) tends to zero for each component separately, so its nullity on \(X\) is at most \(h/l\).
If \(h/l<q-\rho(X)\), the gap from the second bound tends to zero separately and each nullity is at least \(h/l\).
All positive rational thresholds are available.
Thus every component agrees on every \(X\), proving part 3.

### How many tests are needed?

For any \(I\) there is a faithful rank.
Here is a construction also treating large \(I\).
On any finite support one may randomly substitute each letter by a letter of the same inverse convention in a fixed finite alphabet, independently and uniformly within each type.
Use at least one choice for each type present.
A rank on the resulting finite alphabet algebra gives a rank on \(R\) by averaging each matrix over assignments of its finitely many letters.
The rank axioms hold by averaging together on the union of the finite supports.

For each pattern of nonempty finite lists of distinct reduced words, up to renaming letters of each type, use this construction with enough letters to realize the pattern and a finite dimensional witness of independence.
A prescribed assignment on that support has positive probability.
Thus every nontrivial linear combination in the pattern has positive rank, with a bound independent of the coefficients.
There are countably many patterns.
Average the resulting ranks with strictly positive weights summing to one to get a faithful rank.
We can similarly mix in the ranks from any countable list of singularity patterns with coefficients fixed.
We then retain positive nullity on all their renamings.
For infinite \(I\) apply part 3 to the mixture.
For finite \(I\) use part 1.

When \(k\) is countable there are only countably many patterns of square matrices with coefficients, and invertibility is unchanged by renaming.
When \(k\) is uncountable there are at most \(|k|\) patterns, so even taking one faithful extreme rank per noninvertible pattern proves the upper bound.
For the lower bound fix a letter \(a\).
Each \(a-\lambda\) for \(0\ne\lambda\in k\) is a nonunit by scalar evaluation.
For any rank and any finite list of distinct such scalars the sum of the nullities is at most one.
On every left module the corresponding eigenspaces are in direct sum by interpolation.
Apply the dimension rule of [C982](Yin_C_A0982_v1.md#dimensions-of-projected-equations) to addition on their product.
Each rank thus tests only countably many of these failures, giving the lower bound by cardinal arithmetic.
A nonempty family is required even for finite \(k\), for instance to test the zero scalar.

Inverting full matrices and removing rank zero now gives the claimed identifications by [C2409](Yin_C_A2409_v1.md#decision-reviewed-stalk-criterion).
Conversely an isomorphism by the canonical map to a single stalk forces every full square matrix at its point to be invertible in \(R\).

## Current assessment

[Selected decision](#decision-reviewed-free-detection)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T18:57 |
| status | open |
| reason | The simultaneous tests and extremality argument await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Extreme ranks testing matrix invertibility, the least cardinality of a family, dense realization for at most countably many letters and local convex restrictions for infinitely many. |
| argument | [Argument](#argument) | Finite trajectories, irreducible specializations, joining matrix rings, metric estimates, moving thresholds, scalar shifts and averaging over patterns. |
| dependency | [C844](Yin_C_A0844_v1.md#decision-reviewed-spectral-model) | Rational stalks with full squares inverted and rank zero removed. |
| dependency | [C982](Yin_C_A0982_v1.md#decision-reviewed-arbitrary-base) | Additivity on projected products and dimensions under injective matrix images. |
| dependency | [C988](Yin_C_A0988_v1.md#decision-reviewed-free-extremes) | Greatest extensions by free units and the positive-power matrices testing all rational thresholds. |
| dependency | [C2409](Yin_C_A2409_v1.md#decision-reviewed-stalk-criterion) | The common localization and the canonical criterion for a ring to equal its reflection. |
| support | [The26b U002](../audits/literature/The26b/Yin_U002.md#residue-fields-of-finite-type-algebras) | Weak Nullstellensatz for the finite dimensional witnesses. |

### Decision reviewed-free-detection

| Field | Value |
| --- | --- |
| date | 2026-12-29T19:03 |
| status | proved |
| reason | I accept the proof for arbitrary fields, all specified inverse conventions and at least two letters. The test in a single rational stalk is distinct from detection of all nonnegative continuous affine functions. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Extreme ranks testing matrix invertibility, the least cardinality of a family, dense realization for at most countably many letters and local convex restrictions for infinitely many. |
| argument | [Argument](#argument) | Finite trajectories, irreducible specializations, joining matrix rings, metric estimates, moving thresholds, scalar shifts and averaging over patterns. |
| dependency | [C844](Yin_C_A0844_v1.md#decision-reviewed-spectral-model) | Rational stalks with full squares inverted and rank zero removed. |
| dependency | [C982](Yin_C_A0982_v1.md#decision-reviewed-arbitrary-base) | Additivity on projected products and dimensions under injective matrix images. |
| dependency | [C988](Yin_C_A0988_v1.md#decision-reviewed-free-extremes) | Greatest extensions by free units and the positive-power matrices testing all rational thresholds. |
| dependency | [C2409](Yin_C_A2409_v1.md#decision-reviewed-stalk-criterion) | The common localization and the canonical criterion for a ring to equal its reflection. |
| dependency | [The26b U002](../audits/literature/The26b/Yin_U002.md#residue-fields-of-finite-type-algebras) | Weak Nullstellensatz for the finite dimensional witnesses. |
| review | [R2387](../audits/reviews/Yin_R_A2387_v1.md#finding) | Independent verification of the full statement and argument including the specializations, joining and convergence estimates, moving thresholds, arbitrary cardinalities and the two-letter distinction. |

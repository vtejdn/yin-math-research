---
author: Yin
---

# Sparse powers with a fixed commuting multiplier

## Finding

At 2026-12-27T06:51 UTC I independently reviewed the full [statement](../../claims/Yin_C_A2040_v1.md#statement) and [argument](../../claims/Yin_C_A2040_v1.md#argument) of [C2040 v1](../../claims/Yin_C_A2040_v1.md#decision-initial) for Yin.
I worked in a separate agent context and took no part in developing the proof.
I formed my mathematical judgment from the fixed text, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) and the necessary mathematical inputs, without development discussions, drafts or prior findings on C2040.
I then compared the selected dependency decisions and the coverage of their review records with the uses below.

The proof is correct, with \(b\) the positive integer bounding the number of labels as in the sum indexed from \(1\) to \(b\).
The proof of the omitted-zero logarithm estimate uses the stated kernel condition, and the bound depends on the expansion.
This establishes a special case of individual finiteness in the contract.

### Sparsity in the quotient argument

One must distinguish the two roles of a support bound in [C2035 (6)–(10)](../../claims/Yin_C_A2035_v1.md#a-finite-list-of-coefficients-modulo-the-known-rows).
The quotient by \(E_L\) is taken in the full matrix space.
Left translation by \(L\) conjugates the directions within \(L\), and shifting a tail backward preserves the allowed form, so this is a \(\mathbb CH\)-module with injective \(T\).
The same injectivity holds after localization since denominators commute with \(T\).
In particular no sparsity of the iterates of the fixed \(v_i\) in (5) is needed.

After specialization at a torsion character, the selected orbit vectors are in the span of the images of the \(v_i\).
A linear dependence among powers with distinct exponents makes the cyclic space finite-dimensional, and \(T\) on it is invertible.
A fixed projection onto that space and clearing a fixed common denominator multiply the bound on the number of labels of the \(a_{i,j}\) by at most a constant.
The resulting coordinates belong to the smaller Laurent ring used in C2035, since a nonzero denominator in that ring acts injectively on each of its cosets in the larger group ring.
Thus C2035 (9) applies to the nonzero cyclic vector, with the zero case requiring only the localization denominator.
Nonvanishing of each such denominator depends on finitely many torsion coordinates.
The finite cover and sum of adjoint squares in C2035 therefore still give one non-zero-divisor \(a\) and a product \(P(T)\) of the stated commuting factors with \(aP(T)z\in E_L\).

For the return from the quotient, each vector \(w\) obtained from \(z\) by any subproduct has bounded selected supports.
Indeed \(T\) right multiplies its selected iterates by \(X\), and the other operations are fixed translations, scaling and addition.
The component argument of C2035 for \(aw\) needs only this bound on \(wX^{n_j}\) to bound the lengths of paths between input labels.
Likewise, after normalizing the first-order recurrence on a selected residue, the normalized partial sum is a nonzero scalar times a translate of the corresponding iterate of \(w\).
It has the same support size, exactly the hypothesis used in C2035 (8) to exclude a surviving ray of maximal speed.
Centrality keeps the directions in \(L\) upon normalization and reversal.
These two steps remove \(a\) and then all the factors of \(P\), proving the implication in (5) without a bound on the supports of \(X^{n_j}\).

### The simultaneous lift and the exponent

For \(Y=A,X\) the unseparated family \(BAX^{n_j}\) satisfies \(Y_\Omega(BAX^{n_j})=(BAX^{n_j})Y\) by the two intertwining identities and commutation.
The finite lists of outside and inside labels in C2040 include the terms on both sides for both choices of \(Y\).
If \(xg_{i,j}t=yg_{l,j}u\), the same equality at every retained index \(h\) and the reference index \(j_0\) gives
\[
  xg_{i,h}g_{i,j_0}^{-1}x^{-1}
   =yg_{l,h}g_{l,j_0}^{-1}y^{-1}.
\]
Thus all cancellations at an old row and label take place in a single new coordinate, also when the old row of the sum is zero.
The lift preserves both identities for each fixed \(j\).

For any discarded position \(i\), choose the offending \(l\) among all recurrent positions on \(J'\), even if its constant source lies outside the support of \(B\).
Recurrence of \(l\) at \((p,c_i)\) would force every difference in position \(l\) on some infinite subset to commute with every coordinate of \(c_i\).
Those coordinates generate the whole difference group of \(i\) on \(J'\), contradicting the persistent failure of commutation, including when \(l=i\).
Projection onto \(p\) gives the subgroup inclusion, and equal tuples have the same test.
If the new count is \(a'\), then \(a'+1\le a\), so induction and right multiplication by \(A^{a-a'-1}\) put each discarded entry times \(A^a\) in \(E_L\).
The base case follows from one vanishing iterate of \(B_p A\).
The retained entries have central differences and fixed source rows, so numerical matrix units give the finite list in (5).
The input there is \(B_p A^{a+1}\), whose selected iterates equal \(B_p A^a(AX^{n_j})\).
This explains both the exponent and the required bound.
On the one-point set all \(b\) positions recur, including any padded with zeros.

### Removing factors

If \(A=f(X)\), then \(f(T)^b A=A^{b+1}\).
Every intermediate vector belongs to the space of bounded selected supports, so the first-order argument applies to nonzero roots and backward shifts handle zero roots.
The case \(f=0\) gives the zero sequence.

For injective \(A\), the matrix \(F=A^b\) has dense range because the two support projections in its polar decomposition have equal finite trace and its initial projection is full.
Thus the map \(Y\mapsto YF\) is injective.
For a refined residue with infinitely many sparse times, two collisions \(g_i^m s=g_l^m t\) at different times with fixed \(s,t\) imply equality of positive powers with the same exponent.
Separation on enlarged finite sets consequently gives (7) and also excludes output labels from two distinct directions with quotient \(u^{-1}v\) in any prescribed finite set.

In the right multiplication graph an edge \(sf=tf'\) gives \(s^{-1}t=f(f')^{-1}\) for labels of \(F\).
Any two vertices in a component at a sparse time are joined by a path of length at most \(b-1\), so all output quotients \(u^{-1}v\) in the component lie in one fixed finite set.
Different components cannot cancel one another, and a component with zero output has zero input.
At one sufficiently late sparse time, collecting components separately therefore gives \(C_i(m)=Q_i(m)F\) after removing the left translation.
Equation (7) propagates the quotient by \(Q_i(m+1)=g_i^{-1}Q_i(m)X^p\).
On the finite-dimensional span of the tail values of \(C_i\), the inverse to right multiplication by \(F\) is linear, with finite common support from the images of a basis.
It preserves exponential polynomial coordinates.
Right multiplication by bounded powers of \(X\) and an index shift cover all residues, including the zero residue used next.

### Brown measures and the logarithm

Independence of the exponential polynomial sequences on a tail follows by annihilating the other bases by shift polynomials, which act invertibly on the remaining polynomial space after its exponential factor is removed.
Pascal's identity in (7) then gives precisely (8), with the next coefficient added and the last followed by zero.
Each block of \(Z\) is triangular with diagonal \(\alpha g_i\).
The spectral law of this normal diagonal entry is on the circle of radius \(|\alpha|\), and invariant-corner additivity gives the same concentration for the block.

For \(X^n\xi=0\), take \(pm\ge n\) in \(D X^{pm}=Z^m D\) to obtain \(D\xi=0\).
Conversely all the coefficient rows annihilate \(\ker D\), so the expansion and injectivity of \(A\) give \(\ker D\subseteq\ker X^{pm}\) for every \(m\) beyond one fixed threshold.
The increasing kernels thus stabilize at \(\ker D\).
An empty stack forces nilpotence.
Otherwise the restriction of \(X^p\) to the stable kernel is nilpotent, contributing the dimension of that kernel at zero.
C1504 identifies the Brown measure of the complementary compression of \(X^p\) with that of the restriction of \(Z\) to \(F=\overline{\operatorname{ran}D}\).
The latter measure is dominated by that of \(Z\), so this compression contributes no mass at zero.
This comparison uses the rectangular intertwiner on its two supports and requires no logarithmic bound for its inverse.

For each circle the corresponding orthogonal block projection of \(Z\) satisfies the two measure identities of C1505 (1).
By uniqueness and C1505 (3) applied to the inclusion of \(F\), each Brown subspace in \(F\) lies in its own block.
Their join is \(F\) by concentration and C1505 (2).
As there are finitely many mutually orthogonal blocks, their sum is closed, and projection of \(F\) to a block equals the closure of the range of \(D_r\).
Its trace is positive for each listed radius since a nonzero coefficient acts nontrivially in the faithful regular representation.
The power pushforward takes the entire circle of radius \(r\) to that of radius \(r^p\), preserving its total mass.
All traces here are summed, so the masses and the stable kernel dimension add to \(k\).

If \(\ker X=\ker X^2\), successive preimages show that the stable kernel is \(\ker X\).
Triangular additivity gives the complementary compression \(Y\) exactly the positive-radius part of the Brown measure.
Its full logarithm is the finite sum in (4) by the potential at zero.
On that same corner compare \(Y^*Y+C^*C\) with \(Y^*Y\) after adding \(\varepsilon I\) to both.
The reversed resolvent inequality orders the logarithms, and half their traces decrease to the respective logarithmic integrals by monotone convergence after subtraction from a common upper bound.
The first limit is the omitted-zero logarithm because the corner is the initial support of \(X\).
The zero corner gives the empty sum, and for injective \(X\) there is no off-diagonal term.

### Example, sources and limits

On the two-torus the multiplier \(g-h\) vanishes only on the diagonal, a null set.
The \(n\) off-diagonal monomials have total degree \(n-1\), disjoint from both degree-\(n\) diagonal labels and from the off-diagonal lists of all other powers.
Multiplication telescopes the off-diagonal to \(g^n-h^n\) and gives at most four further diagonal labels.
A degree-\(n\) polynomial retains all \(n\) off-diagonal terms of its leading power.
An arbitrary invisible block indeed remains possible for a noninjective projection multiplier.

The selected C2034, C2035, C1504 and C1505 decisions match the mathematical inputs used above.
I checked the coverage in [R2001](Yin_R_A2001_v1.md#review-bindings), [R2002](Yin_R_A2002_v1.md#review-bindings), [R1463](Yin_R_A1463_v1.md#review-bindings) and [R1464](Yin_R_A1464_v1.md#review-bindings).
R1464 cites the initial C1504 decision for the same v1 mathematical text, whose rectangular assertion is separately covered by R1463.
I accept the [HS07 source unit](../literature/HS07/Yin_U002.md#hs07-u002) at its recorded depth for Theorem 2.7, the [power formula](../literature/HS07/Yin_U002.md#powers-and-reciprocals) on pp. 15–18 and [Proposition 2.24](../literature/HS07/Yin_U002.md#invariant-corners) in the author edition.
The operators here are bounded, and rescaling each normalized corner by its trace gives the required weights.
I found no missing substantive source for these uses and did not re-audit the original source proofs.
The [comparison with C2029 (15)–(16)](../../claims/Yin_C_A2029_v1.md#a-left-or-right-fraction-along-a-subsequence) supplies no premise or sign assertion.
This review covers neither a uniform estimate nor completion of A0006.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2040 v1 statement](../../claims/Yin_C_A2040_v1.md#statement) | All hypotheses and conclusions (1)–(4), including the multiplier alternatives, kernel condition, ranks, summed trace and finiteness. |
| [Finding](#finding) | [C2040 v1 argument](../../claims/Yin_C_A2040_v1.md#argument) | Whole proof (5)–(9), weighted induction, both divisions, identification of the radial masses, logarithmic comparison and examples. |
| [Finding](#finding) | [C2034 v1](../../claims/Yin_C_A2034_v1.md#decision-reviewed-unrestricted-gaps) | Simultaneous extractions, cancellation in the lifted action and strict decrease for all pairs, including self-pairs. |
| [Finding](#finding) | [C2035 v1](../../claims/Yin_C_A2035_v1.md#decision-reviewed-support-dichotomy) | Period refinement, both implications (6), cyclic partial sums, specialization, localization (9)–(10) and the subgroup induction (11) under the modified support hypothesis. |
| [Finding](#finding) | [C1504 v1](../../claims/Yin_C_A1504_v1.md#decision-reviewed-affiliated-similarity) | Rectangular intertwining of the two support compressions, Brown measure equality and domination with the inherited trace. |
| [Finding](#finding) | [C1505 v1](../../claims/Yin_C_A1505_v1.md#decision-reviewed-inverse-gram) | Uniqueness, joins and intertwining of Brown projections for the finitely many circles and the inclusion of the invariant range. |
| [Finding](#finding) | [HS07 U002](../literature/HS07/Yin_U002.md#hs07-u002) | Full potential at zero, power pushforward and additivity of Brown measures on invariant corners with their trace weights. |

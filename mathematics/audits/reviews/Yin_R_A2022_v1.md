---
author: Yin
---

# Reversing two abelian factors and lifting the kernel projection

## Finding

At 2026-12-27T09:02 UTC I found the full [statement](../../claims/Yin_C_A2055_v1.md#statement) and [argument](../../claims/Yin_C_A2055_v1.md#argument) of [C2055 v1, fixed at 2026-12-27T08:59 UTC](../../claims/Yin_C_A2055_v1.md#decision-initial) correct.
I reviewed them for Yin as an isolated agent outside proof development.
I formed my judgment from the fixed mathematics, the [A0001 contract](../../tasks/Yin_T_A0001_v1.md#contract) and the necessary inputs before checking the selected decisions and review coverage of the dependencies.
I received no development discussion, draft, defense or earlier verdict on this claim.

The finite list retains finite generation from C2052, including when its members are only virtually abelian.
The application removes the product exclusion in the two stated cases and when fewer than two groups are infinite.
It retains the Fourier cover and the intersection hypothesis and leaves A0001 open.

### From one row to an affine action

With \(h=x^{-1},u=(x')^{-1},k=y,v=z\), the two cross products give \(u^{-1}k=v_1u_1\) and \(v^{-1}h=u_2v_2\).
Conjugating \([h,k]\) first by \(u^{-1}\) eliminates the right factor \(u_1\) against \(h\), and conjugating first by \(v^{-1}\) eliminates \(v_2\) against \(k\).
The second conjugations use the unchanged decompositions and both give \([u_2,v_1]\).
Thus \(uv(vu)^{-1}\) centralizes \([h,k]\), exactly the local calculation needed from C1298.

If (2) fails there are translated boxes of arbitrarily large side with density at least \(2/3+\delta\) for some fixed \(\delta>0\).
For any fixed \(s,t\in L\), the union of the three exceptional sets for \(y,ys,yt\) occupies at most \((1-3\delta)N^r+O_{s,t}(N^{r-1})\) positions.
At a common good position the quotients by \(C(y)\) commute, so \(C(s)\) and \(C(t)\) commute.
Since \(sC(t)s^{-1}=C(s)^{-1}C(st)\), their subgroup is normalized by \(L\), and adjoining \(L\) gives \(\langle L,x^{-1}Lx\rangle\) with abelian quotient.
This proves (3) after conjugation.

If the derived group \(M\) were finite, equality of two commutators \([v,b^n]\) would put a nonidentity \(v\in V\) in the centralizer of an infinite cyclic subgroup of \(B\), hence in \(B\).
This is impossible since \(V\cap B\) is finite and \(V\) is torsion-free.
Likewise an infinite intersection of \(M\) with a conjugate \(D\) of either factor would first put \(M\) in \(D\) by centralization and then \(H\) in \(D\) by normality.
No such \(D\) contains both \(L\) and \(V\).
These arguments also work with the larger groups in the finite-index variant.

The fixed elements of each indicated infinite-order \(g\in D\cap H\) in \(M\) lie in \(D\cap M\), so each multiplier and each finite product has finite kernel.
The pairwise commutators of a finite generating set of \(H\) normally generate \(M\), hence generate it over the group ring of the abelianization.
Thus vanishing after localization would give a single multiplier killing the infinite group \(M\).
A simple quotient exists by finite generation, and the image of \(M\) generates it after localization.
Applying invertibility also to every positive power of \(g\) gives infinite order of \(\sigma(g)\).
The cocycle identity follows by expanding \([gh,b]\).
On \(M\) it yields translations by \((1-\sigma(b))f(m)\), some nonzero.
Hence the common fixed point of \(V\) differs from the one fixed by \(L\).

In (4) equality of the two first factors would force \(y_0^{-1}y\in L\cap A\), and equality of the second factors would give a nonidentity element of \(V\cap L\).
Both intersections are trivial.
The partition ensures infinite order of each \(d_y\), so their commuting affine maps have a common fixed point \(u\).
The product has translation \(s_y(1-t_y/s_y)u\), proving (5) with \(u\ne0,1\).
There are finitely many input cosets and finitely many classes per coset.
After adjoining their constants and \(\sigma(H)\), every parallel line uses the same finitely generated group in (6) and the same infinite-order base.
The uniform estimate gives \(o(N^r)\) positions even after summing over the lines, contradicting the chosen boxes.
Inversion interchanges the two sides of an infinite rectangle and sends boxes to translates of boxes.

### Uniform estimate in arbitrary characteristic

Specializing entries of the multiplication matrices away from the finite denominator list preserves all polynomial identities over the prime field among the listed units and their inverses.
The unital commutative image algebra has a field quotient finite over the specialized base.
The image of \(\alpha\) is either transcendental over the finite prime field, rational greater than one, or a root of its original irreducible polynomial over \(\mathbb Q\).
The last polynomial cannot divide any \(X^j-1\).
Thus the same indices still solve the specialized membership problem, even if some other units become equal.

For (7), the multiplication matrices have integral entries outside the chosen places.
At each retained place the bounds on all conjugates bound the elementary symmetric coefficients with multiplicity.
Every conjugate of \(w\) occurs by extending the corresponding embedding to the normal closure, and the characteristic polynomial is the minimal polynomial raised to \([E:K_0(w)]\), where \(K_0\) is the specialized base.
This also accounts for inseparability.
The normalized valuation extension in The26b applies to the finite normal closure, including at the degree valuation.
The finite places bound the common denominator and infinity bounds the numerator in magnitude or degree, giving only finitely many polynomials and roots.

For fixed \(D\), bad indices at distance \(j\le D\) would give \(|1-\alpha^j|_v<2\epsilon_v/(1-\epsilon_v)^2\), impossible by the choice of \(\epsilon_v\).
For two good solutions the ratio lies in the fixed finite set from (7).
For fixed coefficients, \(j\) and ratio \(q\), the equation has at most one index since \(\alpha\) has infinite order, and \(q=1\) or \(q=\alpha^j\) gives none.
Removing one endpoint per short good pair costs \(O_D(1)\) uniformly.
Dividing by \(N\) and taking the upper limit leaves at most \((|\mathcal V|+1)/D\), which proves (6).

### Finite lists and repeated differences

Coloring \(m<n\) works with the ordered factor indices and the two finite coset lists.
One matching index gives the stated triple since the ordered pair itself is excluded.
Otherwise the multiplicities of \(c_{0n}\) and \(d_{mk}\) are bounded respectively by \(|B_j\cap D|\) and \(|B_i\cap C|\).
Taking the prefix longer than \((l+1)|B_i\cap C|\) permits \(l\) distinct nonidentity ratios at a single later \(k\).
Normality puts these in \(D_0\), disjoint from \(C\) away from the identity.
Eliminating \(v_m\) between columns \(k,n\) gives the displayed product in \(C_0D_0\) for every \(n>k\).
The infinitely many distinct columns can depend on \(l\).
For one row \(d\), equal commutators force a column quotient into \(C_0\cap D\).
Membership of a commutator in either larger factor would conjugate an infinite cyclic subgroup back into that factor by an outsider.
Thus their infinite abelian span meets each factor only finitely by centralization.

For a repeated difference, the full rectangle gives commutativity of \(N\) and \(yUy^{-1}\subseteq N\).
Each generator of \(U\) has at most \(|A\cap B|\) preimages in \(E\), by centralizing \(h\).
If only finitely many \(Dy\) occurred, an infinite intersection with \(B\) would put the finite-index normal abelian core of \(D\) in \(B\), then all of \(D\) in \(B\).
Conjugating back gives \(U\subseteq B\), impossible for \(x\in E\setminus B\).
Distinct cosets \(Dy,Dz\) give \(yz^{-1}\notin D\) and \(yUy^{-1}\subseteq D\cap yz^{-1}Dzy^{-1}\), excluding almost malnormality.
The inverse rectangle covers the other side.

### The two kernel projection arguments

The countable reduction of C2052 retains the additional group hypothesis by intersecting the containing almost malnormal virtually abelian subgroup with the smaller quotient.
The support reduction, character specialization and Laurent recovery through (8) use no product exclusion.
In (9) the inserted inverse cancels the inserted unit, so every representation of \(xy\) contributes once with the multiplication phase in (10).
Every competing product except \(BA\) has a finite factor and contributes only finitely many cosets.
The two coset intersections in the proof have the asserted sizes by (1), and inversion gives the column calculation.
Thus only finitely many axes need deletion to make these exceptions finite on each remaining axis.

For a fixed row the second factors remain bounded after left multiplication by the twisted units.
On a coset \(Yv\), right multiplication by \(u_v^{-1}\) followed by compression to \(Y\) gives a bounded operator.
Clearing a common Laurent denominator on the left commutes with this compression since the lattice preserves its own subspace and its orthogonal complement.
Thus the compressed coefficient is the corresponding rational function almost everywhere.
The scalar change from the lifted monomial times \(u_v\) to \(u_{wv}\) depends only on the label, so it preserves zeros after the row sum.

In rank one, essential boundedness excludes circle poles and partial fractions give the two exponential-polynomial tails.
After taking the common step, distinct remaining bases have no root-of-unity ratio.
Positive upper Banach density of zeros would give a fixed positive gap \(j\) with positive upper Banach density of zero pairs by counting successive gaps.
The difference with multiplier \(\beta_1^j\) reduces \(\sum_i(1+\deg p_i)\) by one, preserving every other leading coefficient up to a nonzero factor.
This proves the induction down to a single exponential.
An infinite row therefore has density one along a tail progression, contrary to (2) on that finite-index lattice even after finitely many exceptions.
A finite basis of the remaining rows has finite combined support.

In higher rank without strip support, discarding the finitely supported rows costs only finitely many columns by finite rank.
In a minimal subspace containing infinitely many remaining row vectors, each proper subspace contains only finitely many indexed rows.
One infinite row on one lattice coset gives infinitely many pairs at a fixed nonidentity shift \(h=t^{-1}s\) by cancellation at \(sw\) in \(pf=q\).
The quotient subgroup is abelian, so this is also right translation by \(h\) on the coset.
Both coordinates of each pair are nonzero on the row subspace.
Testing one pair excludes only finitely many rows for which either evaluation on the minimal pair subspace is identically zero.
For each remaining row both kernels are proper there and hence contain only finitely many indexed pairs.
In the reverse direction each pair excludes only finitely many rows.
The same finiteness holds for exceptional coset positions since the two column maps are injective.
Alternating choices now give the required rectangle with the repeated infinite-order shift, a contradiction.

A finite axis already gives strip support.
For the reversed order the adjoint reverses the formal product and preserves polynomial factors because linear evaluation is injective on each subgroup ring and the evaluated matrices are selfadjoint.
As in C2052, separation of the finite tensor spans by point evaluations makes the strip truncation a formal equality.
The remaining conjugate lattices coincide or have trivial intersection, so linear injectivity and character descent give the selfadjoint lift, the stated linear form and the integer summed trace for either coset orientation.
The example \(1/(2-z_1)\) indeed has support only on a ray, so the higher-rank argument requires no positive full-lattice density.

### Sources and limits

I checked the selected decisions of C2052 and C1298 and the matching independent coverage of [R2019](Yin_R_A2019_v1.md#finding) and [R1249](Yin_R_A1249_v1.md#finding) at the unchanged interfaces above.
I accept the valuation extension at the recorded scope of Stacks tags 00IA and 0ASH without re-auditing the foundations.
I checked the pair case of Theorem A on p. 264 and used the recorded Sharifi and Lech source readings for attribution.
The commutator calculation, pair coloring and weaker zero-density argument are proved locally.
I found no missing source at these uses and made no priority assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2055 v1 statement](../../claims/Yin_C_A2055_v1.md#statement) | All hypotheses and conclusions, including (2), (6), the finite list, repeated differences and both sufficient conditions for the lift. |
| [Finding](#finding) | [C2055 v1 argument](../../claims/Yin_C_A2055_v1.md#argument) | Whole proof from the mixed commutators through uniform specialization estimates, the two array arguments and the unchanged descent. |
| [Finding](#finding) | [C2052 v1](../../claims/Yin_C_A2052_v1.md#decision-reviewed-projection-support) | Group assumptions and coloring, recovery on twisted fibers, averaging, formal strip truncation, linear injectivity and descent with the new strip proofs. |
| [Finding](#finding) | [C1298 v1](../../claims/Yin_C_A1298_v1.md#decision-reviewed-two-abelian-factors) | Local double conjugation for the two specified partial products. |
| [Finding](#finding) | [The26b U001](../literature/The26b/Yin_U001.md#finite-extension-valuation) | Normalized extension of each discrete valuation to a finite extension, including the inseparable case. |
| [Finding](#finding) | [Sha24](../literature/Sha24/readme.md#yin) | Method attribution for the locally checked conjugations. |
| [Finding](#finding) | [R2010](Yin_R_A2010_v1.md#source-scope) | Attribution for the stronger Skolem–Mahler–Lech result only. |
| [Finding](#finding) | [Ramsey, Theorem A](../../literature/pdf/Ram30--umd.pdf#page=1) | Attribution for homogeneous pairs under a finite coloring, proved in C2052. |

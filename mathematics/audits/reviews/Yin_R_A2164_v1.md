---
author: Yin
---

# Independent review of the invisible commutator and the two rank tests

## Finding

At 2026-12-28T13:26 UTC I independently reviewed for Yin the whole statement and argument selected by [C2199 v1, initial decision](../../claims/Yin_C_A2199_v1.md#decision-initial).
I worked in a separate context, took no part in development and received the fixed proposal and its necessary inputs without development dialogue, author defenses or prior findings on the proposal.
I find the argument valid, including the unconditional group assertions and both conditional constructions.

### The marked groups

The unit increments put the last event, if it exists, at a stage at least \(F_0(n)\).
Non-events and superseded events are detectable by finite simulation, and an unbounded approximation has no last event.
Thus each finite set gives exactly one live code strictly above \(F_0(n)\), while each infinite set gives none.
This uses precisely the domination and infinitude tests of [C2180](../../claims/Yin_C_A2180_v1.md#tables-whose-first-possible-nonzero-digit-is-arbitrarily-far-away).

The identity augmentation and rank one in [C2013 (1)](../../claims/Yin_C_A2013_v1.md#statement) ensure both a nontrivial mark and a zero kernel after killing all marks.
The [C2174 pair construction](../../claims/Yin_C_A2174_v1.md#two-decisions-at-one-interval-length) allows one marked group at first index zero and trivial marks at every other first index.
The remaining relators are enumerable because only deaths require additional relations.
The cyclic maps in both rounds of HNN extensions are isomorphisms onto their images, including the trivial cases in the first round.
The [normal form used in C413](../../claims/Yin_C_A0377_v3.md#normal-form-source) thus preserves the base and excludes torsion by cyclic reduction.
The resulting countable union qualifies for [C413](../../claims/Yin_C_A0413_v1.md#two-elements-of-a-finitely-presented-group).
The images of the finitely many letters defining \(X_j\) suffice to enumerate the later commutators in the fixed \(U\).

The power maps permute each finite nonzero eigenvalue set, so a common multiple of the orders forces both spectra to be \(\{1\}\).
For nonzero nilpotent \(N\), its class modulo higher powers spans a line since \(N=N^2 P(N)\) would force \(N=0\).
On this line conjugation by the unipotent second image would act by \(2\), impossible even in characteristic two.
At every maximal ideal the map \(Z\mapsto SZS^{-1}-2Z-ZN\) therefore reduces to a unipotent operator minus twice the identity.
Its unit determinant over the ring excludes any surviving \(N\), including entries in the nilradical.
This gives factorization for every indicated representation, with uniqueness by surjectivity and finite groups covered by permutation matrices.

The free product kernel separates the conjugators by the actual reduced words \((t_{i+n}a_i)^j\).
For the two allowed subscripts only \(i=0\) and the given positive difference can occur.
The coset injection in (2) consequently gives exactly (3), with no relation at \(n=1\).
Every nonzero power of the extra generator retains all \(2j\) initial blocks.
Between two occurrences of \(y^{\pm1}\), reduction can only take a subsequence of the free letters in the original factors, each using one subscript.
Thus fewer than \(2j\) factors preserve all equalities of the encountered cosets, irrespective of individual word lengths.
The shift preserves the full list of relations, and the common direct factor has the same second marking at every odd index.
The finite presentations follow from (3) and the fixed finitely presented factors in the first scope.
The recursive ambient product embeds by C413, with \(sr\) of infinite order by projection to the shift.

Collapsing the parallel edges gives a tree, so each finite cycle has zero sum in every parallel family.
Successive differences along \(b\langle h\rangle\) give a basis by finite partial summation.
Conjugation translates the based loop, and the connecting path cancels in the cycle.
The basis indexed by \((p,b)\) therefore has the regular action of the semidirect product, with the direct factor acting trivially.
The same graph gives freeness, and the sole added commutator is nontrivial before quotienting.
Any bound on normal generators of a nontrivial kernel must cover at least one nonidentity element and hence be at least \(2j(n)\).
An eventual \(0'\)-computable bound would decide survival by a finite search using enumerable death, up to finitely many hard-coded exceptions, contradicting completeness of the injectivity set.
An ordinary computable length bound together with eventual agreement through that bound would kill every normal generator.

### Regular nullities

Each power approximating a kernel projection still contributes a single marked subgroup per occurrence in a mixed word.
The contractions converge strongly, giving trace agreement at every permitted word length.
For \(T_n\) the common upper norm bound \(2\|T\|\) permits a single power with trace below one at the injective sample and eventually at every odd index.
An integral kernel trace must then vanish.
The finite matrix comparison uses the group-ring expressions under the corresponding representations.

For a live \(l>0\), the commutator in (4) is trivial exactly when the free word \((t_e a_0)^l\) indexes the corresponding factor of \(C\).
This requires the matching positive odd index, and \(l=0\) is dead.
In every remaining live case the nontrivial commutator minus one is injective by infinite order.
The auxiliary equations for (5) preserve the kernel by unique substitution, including inverse occurrences.
Under failure the [C2174 endpoint construction](../../claims/Yin_C_A2174_v1.md#summing-the-nullities-without-a-prescribed-half-projection) supplies the required masses in either scope.
Only the finitely presented question needs the recursive wreath product embedded in the fixed second \(U\).
An interior edge kills either adjacent interval, while a zero edge separates the tests on its two sides.
For \(l\) unit edges the three unitary components give squared norm multiplier \(3(l+1)\), hence diagonal trace \(b_{el}/(l+1)\) at each site.
The \(l+1\) origin positions each require two zero edges and \(l\) unit edges, giving (7) also for singleton intervals.

The [affiliated graph equations](../../claims/Yin_C_A2174_v1.md#keeping-just-one-occurrence-of-the-variable) use actual inverses, and passing to the Gram matrix preserves the kernel.
Each varying signed letter in \(Z_e\) occupies one position, so its row in \(Y\) can be taken to be a coordinate vector.
Thus conjugation by \(s^e\) fixes \(Y\) and replaces \(t_0\) by \(t_e\) in \(D'\).
Eliminating \(u\) gives the claimed intersection.
The [C2180 change of columns](../../claims/Yin_C_A2180_v1.md#turning-two-subspaces-into-a-single-translate-test) works over affiliated modules since multiplication by the preceding block matrix gives \(2bI\).
The odd exchange yields the two indices \(n,-n\), of which the latter contributes zero.
The added rows force both \(b\xi=\eta\) and \(-b\xi=\eta\) in the intersection and supply the missing labels.
Equation (1) follows, and a positive rational lower bound would bound each live code effectively by comparison with \(2^{-j(n)-2}\), requiring no oracle for the variable group's word problem.

### The moving marking and limits

In the second quotient the retractions verify the full \(\mathbb Z^2\) on \(x,y\), and the free factor on \(v\) introduces no further relation.
Applying \(\alpha^n\) to \([y,v^n x v^{-n}]\) gives \(v^n[y,x]v^{-n}\), verifying the sign and the exact marked kernel.
Right coset decomposition therefore transfers both traces of [C2196](../../claims/Yin_C_A2196_v1.md#two-scopes) on the original sparse inputs.
Its joint prescription for the rate obstruction and complete zero set is allowed also with the first factor variable.
The deletion conclusion uses [C2090 (1)](../../claims/Yin_C_A2090_v1.md#statement) at its universal scope.

I checked the declared inputs at these interfaces and the recorded source identifications for the embedding and normal forms.
I did not re-audit the underlying external proofs, the complete dependency chains or any Task for completion.
Neither integrality assertion is decided here.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2199_v1.md#statement) | All marked quotient, kernel, representation and length assertions, both rank criteria in both scopes and the conditional witnesses. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2199_v1.md#argument) | Whole proof from the event codes through the moving marking, including all six declared input interfaces. |

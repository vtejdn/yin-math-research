---
author: Yin
---

# Independent review of transcendence after finite field reduction

## Finding

At 2026-12-29T03:26 UTC I independently checked the full statement and argument of [C2235 v1, initial decision](../../claims/Yin_C_A2235_v1.md#decision-initial) for Yin.
I was the isolated reviewing agent and took no part in developing the proof.
I received the fixed proposal, checked the indicated law and algebra inputs, and saw no prior verdict or development discussion.
I reread the argument after the clarification about negation and addition of source locators.
The proof passes for the stated characteristics, parameters, measures, local rings and matrix reductions.

### Finite sets

The two squared images have equal cardinality because the lower bound from fibers of size at most two matches the count of negation orbits.
In the reflection-invariant cases the two reflections generate all prime-field translations.
Each full coset contributes a factor \(x^p-x-\gamma\) for a constant \(\gamma\).
Pairing opposite cosets gives the asserted polynomial in \(U(x^2)\), with the zero coset contributing \(x(x^p-x)\) to \(H(x^2)\) when present.
Squarefreeness ensures \(H'\ne0\) in the derivative case.
The degrees of the two eigenpolynomials are \(p\deg K'+m\) and \(p\deg K+m+1\), respectively.
The gap below the leading term is at least \(m>1\), so the coefficient introduced one degree lower by the affine substitution cannot vanish.

Otherwise there is one missing successor in the cycles of translation by two.
Zero belongs to a proper run since \(1\) is absent, and negation interchanges its ends.
This forces the stated range of \(l\).
On each side of the squared-set equality, collisions across distinct full cosets occur only for opposite cosets, and none reach the incomplete run.
One representative coset therefore suffices per pair, and all three sums there vanish because \(6<p-1\).
The odd integers \(1,3,\ldots,2l+1<p\) have distinct squares modulo \(p\) since two cannot sum to \(p\).
The indices from \(0\) to \(l\) on the other side are also distinct up to sign.

I summed the polynomials defining \(B_1,B_2,B_3\) symbolically over the rationals and verified both factorizations after substitution by exact expansion.
The summation denominators involve only primes at most seven, and \(l+1\) is a unit.
The first equation rules out \(D=0\) by subtraction and gives \(a=(2l+1)(2l+3)/D\).
Thus the endpoints that could annul \(W\) would give \(a=-1\) or \(a=0\).
Exact division gave
\[
 243R_3+4V=(12960z^4+33912z^3+3060z^2-22494z-887)R_2.
\]
I obtained \(-41861156908032=-2^{10}3^{15}\cdot7\cdot11\cdot37\) for the displayed row construction.
The column ending in \(1\) witnesses singularity at any common root.
I verified both exceptional factorizations and obtained \((-3)^5\equiv-1\pmod{11}\) and \(56^{18}\equiv-1\pmod{37}\).
The only possible prime-field roots \(8,23\) exceed \(4,17\), respectively, even though \(a\) originally ranges over the algebraic closure.
At \(p=7,\ a=5\), both \(0,2\) lead to \(\pm2\) and \(-2\) leads to zero.
At \(a=-1\) zero maps to itself.

### Measures

The only predecessor of \(1\) is \(1\), contributing half its mass, and opposite targets get equal masses.
For a nonempty superlevel set \(E=\{x:\mu(x)\ge t\}\) with \(t>0\), each edge leaving it carries at least \(t/2\) and each entering from outside carries less.
At least one leaves, so strictly more must enter from positive sources.
Including internal edges gives at least \(2\lvert E\rvert+1\) incoming from the support, while the total is at most \(2\lvert E\rvert+2\), with the excess possible only at zero.
Missing edges would occur in pairs by symmetry of \(E\) or multiplicity at zero.
Consequently zero is supported and the support is closed under taking predecessors as well as successors.
The resulting translation by two reaches \(1\), a contradiction.
For a stationary complex measure, domination of its variation by the transported variation is equality because the total masses agree.
For Cesàro means, diagonal extraction retains any positive lower bound on a fixed finite set and yields mass at most one by finite partial sums.
Finite indegree passes the stationarity equation to this limit because the endpoint error is at most \(1/N\) in each coordinate after \(N\) terms.

### Completion and reduction

Negating (2) fixes \(P\) before choosing \(n\) for each \(b\).
One splitting field and an exponent \(L\) covering all root multiplicities suffice throughout.
For that \(n\), \(N\ge L(n+b)\) gives the asserted continuity by ideal inclusion and \(R\)-linearity.
This also covers \(P=1\).
In the graded proof of separatedness, every term above the largest generator degree has a factor from \(\mathfrak m\) multiplying an element of \(uR\).
Thus a nonzero \(u\) in the intersection would give \(1\in\mathfrak m\) by cancellation.

The orbit polynomials have coefficients fixed by the residue Frobenius and represent indicators since \(x^Q-x\) has simple roots.
Raising to the \(p\)-th power improves congruences from order \(r\) to at least \(\min(r+1,pr)=r+1\).
This proves convergence, idempotence and uniqueness as claimed, including orthogonality and the partition of unity.
Each substitution preserves the ideal because its reduction takes \(F_Q\) to itself, so uniqueness gives precisely the inverse-image identities on lifts.
An inconsistency after normalizing the integer system over \(\mathbb Q\) would annihilate \(\Lambda(1)\) by a nonzero integer.
Injectivity on \(R\) excludes this even if \(\Lambda(1)\) reduces to zero.
Uniform spreading works because an equivariant map between two transitive Frobenius orbits has equal fiber sizes.
For \(y\ne0\), equality of pushforwards gives the total predecessor mass as the sum of the masses at \(y,-y\), hence twice that at \(y\), including points outside \(F_Q\) after extension by zero.
At zero all predecessor mass goes to the unique target.
These linear identities give stationarity even for signed masses.

The reduction image is a finite field, so localization at its kernel gives the required local domain.
A lifted monic relation places the \(n\)-th power in the matrix ideal over \(\mathfrak m^n\), contradicting the single uniform bound of (2) since \(k\ne0\) in characteristic zero.
Any finite list of powers has finite combined support, so its independent columns stay independent under field extension.
Applying \(u\mapsto (1-u)/c\) to [C2218 (1)](../../claims/Yin_C_A2218_v1.md#a-single-law) gives \((1-X)^2\sim q(X^2-1)\) with \(q=-1/c\).
Together with symmetry this gives both trace identities after multiplying the normalized trace by \(k\).
For \(c=1/8\), \(-8\) avoids both excluded residues when \(p\ge11\).
The final example has integral symmetric moments by the Laurent expansion, and replacing \(g\) by \(g^2\) preserves the identity coefficient.
For its inverse branches a maximal positive atom exists by summability and cannot occur away from zero, while a maximum at zero forces the same maximum at \(-2\ne0\).

### Sources and limits

I checked the cited edition of the Stacks Project, *Commutative Algebra*, revision ed88ff78, against the local text.
[Lemma 31.1](../../literature/pdf/The26b--algebra-20261002.pdf#page=63) and [Lemma 31.3](../../literature/pdf/The26b--algebra-20261002.pdf#page=64) apply to the finitely generated graded algebra, the finitely generated \(\mathbb Z\)-algebra and its localization.
I checked the leading coefficient argument and these specializations.
The local separatedness argument uses the graded construction of [Lemma 51.2](../../literature/pdf/The26b--algebra-20261002.pdf#page=121) to prove the case \(M=R,\ I=\mathfrak m\) of [Lemma 51.4](../../literature/pdf/The26b--algebra-20261002.pdf#page=121).
I checked that argument directly, without relying on the general module theorem.
Only the law and normalization of C2218 enter this application.
Existence of a realization, the question of infinitely many denominator primes and the full Task lie outside this conclusion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2235 statement](../../claims/Yin_C_A2235_v1.md#statement) | All quantifiers, parameter and characteristic restrictions, local and matrix conclusions, finite sets, stationary measures and escape. |
| [Finding](#finding) | [C2235 argument](../../claims/Yin_C_A2235_v1.md#argument) | Entire proof including the polynomial identities, exceptional primes, edge counts, completion, indicator lifts, descent, scalar extension and final example. |
| [Finding](#finding) | [C2218 law](../../claims/Yin_C_A2218_v1.md#a-single-law) | Equation (1), symmetry and trace normalization only. |
| [Finding](#finding) | [The26b finite generation](../literature/The26b/readme.md#yin-on-countably-generated-algebras) | Lemma 31.1 with the integer specialization in Lemma 31.3, pp. 63–64, checked in the cited edition. |
| [Finding](#finding) | [The26b intersection](../literature/The26b/readme.md#yin-on-regular-parameters) | Attribution and comparison with Lemmas 51.2 and 51.4, p. 121, for the local separatedness argument only. |

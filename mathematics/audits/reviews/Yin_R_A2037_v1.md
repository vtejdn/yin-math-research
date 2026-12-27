---
author: Yin
---

# Integer kernel dimension from restrictions on abelian subgroups of the quotient

## Finding

At 2026-12-27T10:58 UTC I independently reviewed the whole statement and argument selected by [C2070 v1, initial decision of 2026-12-27T10:55 UTC](../../claims/Yin_C_A2070_v1.md#decision-initial) for Yin.
I was an isolated reviewing agent with no part in developing the proof.
I formed my mathematical judgment from the fixed text, the [A0001 contract](../../tasks/Yin_T_A0001_v1.md#contract) and the necessary mathematical inputs, without development discussions, drafts, defenses or prior verdicts.
I then checked the selected decisions and review coverage of the direct dependencies.
I find the proof correct, including the entrywise version and both global sufficient conditions.
The result retains the Fourier cover and the finite intersection hypothesis and leaves the unrestricted Task open.

### Moving one factor

By (1), distinct listed conjugates have finite intersection.
Also, for a listed conjugate \(C\), if \(C\cap hCh^{-1}\) is infinite then \(h\in C\).
In particular an element centralizing any infinite subgroup of \(C\) lies in \(C\).

Every product ending in \(B_j\) contains \(B_j\) and is invariant under right multiplication by it.
If their union covers \(E\), the first indices in that union avoid both \(i\) and \(j\).
Otherwise a fixed \(w_0\in E\) outside that union can be taken outside \(B_j\), even if the union is empty, since \(E\) is infinite and \(B_i\cap B_j\) is finite.
The whole set \(w_0F\) then avoids those products.
For this second choice \(k=j\), and even for the competitor \((j,i)\) the groups \(w_0B_jw_0^{-1}\) and \(B_j\) are distinct.
In both choices the second factor has label different from \(k,s\).
This verifies the three distinct conjugates needed for (4) without imposing the four-product hypothesis of C2069.

The moving set need only contain arbitrarily large translated boxes in one lattice coset.
Partition the occupied positions there by a chosen product and the two right cosets of the factors modulo free abelian subgroups of finite index.
Finiteness gives the same cell on a subsequence with a fixed positive lower bound on the proportions.
The right quotient at \(v_0\) cancels \(g\) and gives \(t_v\), with the first factor in one free abelian group \(U\le A\) and the second in one \(V\le B\) conjugated by \(p_{v_0}\) as in (4).
Since \(t_d\) has infinite order in \(D\), it cannot belong to \(A\).
Thus \(b_d\ne e\) has infinite order in \(V\) and lies outside \(D\).

### Simultaneous commutation and returns

For \(v\in P_0\), \(t_dt_v=t_{d+v}\) gives \(b_da_v\in UV\), and \(b_d\) commutes with \(b_v\).
In C2055's mixed calculation take the first group to be \(V\), the second \(U\), both first factors \(b_d\), and second factors \(a_v,a_{v'}\) for \(v,v'\in P_0\).
Both cross products are in \(UV\).
The two conjugations in that calculation use only commutation within each factor group and these two decompositions.
They give pairwise commutation of the \(c_v\) on \(P_0\).
The homomorphism \(v\mapsto t_v\) on the full lattice gives (5) by multiplication.
If \(c_v\in D\) for \(v\ne0\), then \(b_d^{-1}t_vb_d\in D\) contradicts the intersection property above.

For any current positive-density set with proportion at least \(\delta\) along boxes of side tending to infinity, take \(m>2/\delta\) distinct fixed shifts along \(e_1\).
Each boundary loss is \(O(n^{r-1})\) in a box of side \(n\).
The sum of pairwise overlap sizes is at least \((m\delta/2-1)n^r\) for large \(n\), by counting multiplicities at each point.
A fixed pair recurs with positive proportion on a subsequence, and translation gives either sign of its difference.
This supplies the initial \(d\) and then all the successive \(k_j e_1\) with alternating signs, since each step intersects the old set with one translate of itself.
No uniform lower bound over the steps is needed.

For any finite collection of tail subsums \(a\), one \(x\in P_m\) works for them all when \(m\) includes all the indices used.
Both \(x+ae_1\) and \(x+(a+k_1)e_1\) belong to \(P_0\).
By (5) the corresponding quotients are the conjugates of all the selected generators by the same \(t_x\).
Hence \(N\) is abelian even though the base \(x\) may change with the finite collection.
The positive tail terms alone yield infinitely many distinct sums.
Equality of generators for distinct sums would put \(c\) in \(D\) by centralization of an infinite cyclic subgroup of \(D\).
If \(c\) had finite order \(n\), two distinct commuting conjugates would have conjugate lifts \(u,v\) with \(u^n=v^n\in Z\) and \([u,v]\in Z\).
Then \([u,v]^n=[u^n,v]=e\) and torsion-freeness gives commutation, followed by \(u=v\) from \((uv^{-1})^n=e\).
Thus the generators have infinite order.

An infinite \(N\cap C\) forces \(N\le C\) by centralization.
Two distinct generators in \(C\) give an infinite cyclic subgroup in \(C\cap w^{a-b}Cw^{b-a}\), so \(w^{a-b}\in C\) and \(C=D\), contradicting \(c\in N\setminus D\).
All conjugating elements lie in \(Q_0\), so conjugation back by \(w_0^{-1}\) preserves the family of listed conjugates and places the translating element in \(B_k\).
This gives the first alternative when \(N\) is infinitely generated.

### A normalizing power and the two global exclusions

For finitely generated \(N\), express a finite generating set in the generators of (6) and fix one subsum representation for each exponent used.
Every term beyond their finitely many indices translates those exponents into allowed subsums.
Thus conjugation by each such power sends \(N\) into itself.
For later terms \(p,-q\) of opposite signs, iteration \(q,p\) times respectively gives inclusions for mutually inverse conjugations by \(w^{pq}\) and \(w^{-pq}\).
This gives equality, also on the characteristic subgroup of \(m_0\)-th powers, free of positive rank since \(N\) is infinite and \(m_0\) kills its finite torsion subgroup.
A root of unity eigenvalue would make some positive power minus the identity singular over the rationals, giving a nonzero integral fixed vector.
That vector would belong to the finite intersection \(N\cap D\), impossible.
Conjugating back gives the second alternative with the normalizing power itself.

Finite generation of all abelian subgroups excludes the first alternative.
In the second, \(P\cap\langle w\rangle\) is trivial by finiteness and the infinite order of \(w\), so the generated group is finitely generated metabelian with action \(T\).
If all eigenvalues had modulus at most one, the degree \(r=\operatorname{rank}P\) characteristic polynomials of \(T^n\) would have integer coefficients bounded in absolute value by the corresponding binomial coefficients.
Their finite root set would contain all powers of each nonzero eigenvalue, forcing roots of unity.
For an eigenvalue of modulus greater than one, evaluation of a nonzero left eigenvector on a suitable basis vector gives exponential growth of its iterates in the basis word length, against ambient length at most \(2n+1\).
Also any finite-index nilpotent subgroup would contain \(w^a\) for some \(a>0\) and a nonzero vector in \(P\).
Repeated commutation applies \(T^a-I\) repeatedly to that vector and never gives zero, contradicting nilpotence.
This verifies the two separate exclusions.

### Use of the reviewed inputs and source scope

For each entry, C2056's \(E_{ab}\) involves only infinite groups, and C2058's \(D'_{ab}\) supplies exactly the fixed right cosets and the cover (3) by the other pairs.
Every such pair has a tested endpoint.
With at most one tested index among the endpoints of \(E_{ab}\), that index can serve at both ends in C2058 (3), independently for each entry.
If there is none, \(D'_{ab}\) is empty and no choice is needed.
C2058 therefore supplies C2056's conclusions for either cover orientation, including the summed regular trace, the entry spaces and the selfadjoint idempotent lift in the specified localization.

The selected decisions below have independent coverage in [R2025](Yin_R_A2025_v1.md#finding), [R2023](Yin_R_A2023_v1.md#finding), [R2022](Yin_R_A2022_v1.md#finding) and [R2036](Yin_R_A2036_v1.md#finding), respectively.
I checked the interfaces and the adapted calculations here, relying on the unchanged projection and descent results within that coverage.
This review does not reassess all their transitive inputs.

For source completeness I checked Damianou, arXiv:1507.02419v1, the proof of Theorem 1 on pages 1–2.
Page 1 gives the bounded-coefficient argument for monic integral polynomials with roots in the closed unit disk, and the proof on page 2 obtains the root of unity conclusion for nonzero roots.
The reference attributes the argument to Kronecker.
C2070 proves the needed specialization directly using the integral matrices \(T^n\).
I found no unresolved source use in the reviewed argument.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2070 v1 statement](../../claims/Yin_C_A2070_v1.md#statement) | Both global conditions, the local and entrywise tests, both cover orientations, summed trace, entries and lift for every finite list. |
| [Finding](#finding) | [C2070 v1 argument](../../claims/Yin_C_A2070_v1.md#argument) | Whole proof including the reversed product, common translations for finite subsums, the two opposite returns, spectrum, distortion and virtual nilpotence. |
| [Finding](#finding) | [C2058 v1](../../claims/Yin_C_A2058_v1.md#decision-reviewed-translated-boxes) | Fixed positive-rank lattice cosets in the competing rectangles and application of (3) including empty sets of pairs. |
| [Finding](#finding) | [C2056 v1](../../claims/Yin_C_A2056_v1.md#decision-reviewed-two-ends) | Group assumptions, active ordered pairs, coincident clearing indices, trace normalization and precise projection and lift conclusions. |
| [Finding](#finding) | [C2055 v1](../../claims/Yin_C_A2055_v1.md#decision-reviewed-reversed-product) | Mixed commutators with first group V, second group U and both first factors equal to the same element. |
| [Finding](#finding) | [C2069 v1](../../claims/Yin_C_A2069_v1.md#decision-reviewed-third-subgroup-obstructions) | Positive-density extraction, right quotients, commutator identity and central lifts checked for the present competitors. |
| [Finding](#finding) | [Dam01, arXiv v1](../../literature/pdf/Dam01--arxiv-v1.pdf#page=1) | Attribution for the unit disk argument in the proof of Theorem 1, pages 1–2. The matrix argument is complete locally. |

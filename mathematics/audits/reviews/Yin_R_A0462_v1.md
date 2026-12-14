---
author: Yin
---

# Independent review of the determinant bound from stationary finite partitions

## Finding

At 2026-12-13T23:57 UTC I independently reviewed for Yin the entire [C519 candidate of 2026-12-13T23:52 UTC](../../claims/Yin_C_A0519_v1.md#decision-initial), unfiltered Git blob `98d8ba8e3c9797881a9b12f0a3ed2684096b5809`.
I worked in a separate agent context and took no part in developing the proof.
I received the fixed locator, hash and review assignment without the development discussion, author defenses or previous findings on C519.
I formed my findings from the candidate, the [Task contract](../../tasks/Yin_T_A0006_v2.md#contract) and the mathematical inputs before consulting the reviews of the supporting claims.

**Verdict.** The proof establishes (3) on the specified ring, persistence of the bound and convergence of nullities under the stated moment limits, and both exclusions for the tuple of C511.
The example satisfies the partition hypothesis with infinite components.
The graph hypothesis concerns the generating list jointly.
The result gives neither a bound on all of \(\mathbb ZG\) for an arbitrary extension nor a resolution of the unrestricted or torsion-free questions in A0006.

### Central supports and finite sections

For a central projection \(e\), one has \(\tau_N(ea)=\sum_{i,j}\|eX_{ij}\|_2^2\).
Thus the central annihilators of \(X\) are exactly those of \(a\).
Orthogonal projection onto class functions gives the finite rational class averages in C418, since a square-summable class function vanishes on each infinite class.
The support of \(a\) is conjugation invariant, so the subgroup \(L\) it generates is normal.
Intersecting the centralizers in \(L\) of its finitely many generators gives a center of finite index.
For index \(k\), the determinant of left translation on the free module over the central group ring takes \(z\in Z(L)\) to \(z^k\).
It kills commutators, whose \(k\)-th powers already lie in the center.
This verifies the [calculation behind C406](../../claims/Yin_C_A0412_v1.md#the-fourier-support-of-a-central-projection) without a bound on finite subgroup orders.
Finitely many torsion generators give finite determinant image and a finitely generated torsion center, hence a finite subgroup by the finite index of that center.
Consequently \(L\cap P\) is a subgroup.
It is finite because its intersection with \(Z(L)\) is finite and its image in \(L/Z(L)\) is finite.
The quotient \(L/(L\cap P)\) is abelian by the commutator calculation and torsion-free since an element with a power of finite order has finite order.

In C406 amenability supplied the initial finite vector.
Here \(a\) is already a finite sum.
The twists preserve the trace and the center of \(\mathcal N(L)\), and fix \(q\) since the homomorphism vanishes on \(L\cap P\).
Only the constant coefficient contributes to the trace against \(1-q\), so positivity gives \(s(a(w))\le q\).
A common part of \(d+1\) defects annihilates every coefficient by interpolation after shifting the powers.
It lies under \(q\) and annihilates \(a_0\), hence vanishes.
The defects commute, so on each atom of any finite family at most \(d\) occur.
Their common trace must vanish, also when \(d=0\).
For a rational column basis \(U\) of the nonzero range in the finite regular representation, \(U(U^*U)^{-1}U^*\) has rational entries.
The identity column recovers the group coefficients of \(q\), and the zero case gives \(q=0\).

On the positive singular spectrum of \(eB\) the integrand in (4) is \(\log d+2h\log t\).
The rank agrees on the two sides of the rectangular matrix by polar decomposition.
The finite cost of the denominator rules out both a finite negative integral and \(-\infty\), and zero rank contributes zero.
The atoms below \(e\) reduce \(B\) on the input and output sides, so their positive spectral measures add.
Each conjugate of a generating projection remains central in \(\mathcal N(N)\) and rational by normality.
Consequently all blocks of the products, hence the finite sections themselves, have entries in \(R_0\).
This verifies (5) for every cylinder projection.

### Conditioning and the root average

In (1) a change of representatives acts by left and right unitaries from \(N\).
Substitution of \(c_{s,h}\) in (6) cancels both copies of \(\sigma(h)\), leaving exactly \(\sigma(sh)^{-1}g\sigma(rh)\).
In the Gram polynomial the intermediate unitaries cancel, and the last conjugation disappears against a central cut.
Writing \(\tau_n=\operatorname{Tr}_n\otimes\tau_N\), the conditional calculation for a diagonal block \(T\) is
\[
 \tau_n(e_C\beta_h(T))=\tau_n(e_{\Theta_h C}T)
       =\int_C u(T)(\Theta_h\omega)\,d\mu(\omega).
\]
Here \(\beta_h^{-1}(e_C)=e_{\Theta_h C}\) follows by applying the cylinder transformation to \(\Theta_h C\).
This checks the direction in (8) even for a nonsplit extension.

The cylinder functional has absolute value at most \(n\|T\|\int |f|\,d\mu\) on a real cylinder function \(f\), by refinement into disjoint atoms.
Thus (7) extends continuously in \(L^2\), and tests on cylinders extend to indicators of measurable sets by approximation in measure.
For every fixed \(F\), centrality and \(p(0)=0\) turn each cylinder test of the sum in (8) into the trace of the polynomial on the cut Gram matrix.
C466 gives a majorant of twice the omitted-zero singular logarithm after taking that trace.
Only the spectral interval matters for this use of C466.
The countable family of finite \(F\), sites and translates admits a common set of full graph measure.
Its inverse image under the graph coordinate has full measure for every allowed joint law.
Thus selecting \(F_o\) using extra information preserves these inequalities.

Under rerooting by \(s\) the new part is \(F_s s^{-1}\).
On \(s\in F_o\) this equals \(F_o s^{-1}\), contains \(s^{-1}\) and has unchanged size.
By (8) its root value equals the original value at \(s\).
Stationarity now gives (9) by summing the indicators of membership of \(s^{-1}\) divided by the new part size.
The sum of absolute contributions before expectation is at most \(C_p\), even for unbounded part sizes.

The compression in \(Y_F\) tests sites between successive \(Y\) or \(Y^*\) factors.
Expanding each entry into its generators can only add intermediate sites to the path being tested.
Every discarded path of length at most \(2b_0\deg p\) must use an absent edge when the ball is contained in \(F\).
The pattern projection commutes with every block and kills that step in either direction.
Testing on all subcylinders gives the claimed equality of conditional values there.
The possible ball is bounded by a fixed finite set for this polynomial.
A first crossing has an endpoint there, giving the error \(2C_pD_r(\delta+2/a)\) by stationarity.
The expected full root value is the group trace by (1) and (7).
Sending the crossing bound to zero first permits \(p_M-p_l\) to increase to its limit under the finite spectral measure.
The resulting trace bound is \(2\mathcal P(Y)\ge0\), including the zero matrix.
Restriction to \(G\) preserves the spectral law by the right coset decomposition.

### Moment limits and the example

For fixed \(R>M_0\) the higher moment estimate makes every polynomial tail beyond \(R\) tend to zero in absolute integral, by bounding each monomial separately.
The case \(k=0\) controls the tail of a bounded continuous test.
Uniform polynomial approximation on \([0,R]\) thus proves weak convergence.
The first moments bound the positive logarithmic integrals, and multiplying this moment bound by \(\sup_{x>R}(\log x)/x\) controls their tails.
By (3) the negative parts have uniformly bounded integrals.
The triangular test differs in integral from the atom at zero by at most \(C/|\log\epsilon|\) for each approximant.
Its limiting integral tends to the limiting atom, proving convergence of nullities.
After subtraction of the atom contribution the truncated logarithmic integral is over positive \(x\) alone.
Weak convergence with the tail estimate passes the nonnegative bound at fixed \(\epsilon\).
Monotone convergence of the negative parts then gives the asserted bound.

The extra cyclic coordinate commutes with the tuple, and its integral in each monomial is the indicator that the total exponent is zero.
With two cyclic coordinates the extra crossing probability is at most \(4/a\) using the two independent shifts.
Adjoint substitution into the fixed words of the size-ten integral pencil requires no unitarity at the approximating indices.
Dividing the summed trace by the inner size preserves the inequality and fixes the Gram mass at ten.
The resulting Gram moments would force a nonnegative integral for the pencil in C511 (2).
I checked that input against [R454](Yin_R_A0454_v1.md#finding).
Off the countable exceptional set every constituent determinant is nonzero and the negative contribution of each perturbed block on the circle is at least one after weighting by \(w_j/N_j\).
This gives the required contradiction for the product trace.

In the example, finite regular expansion multiplies the summed trace by \(|L_0|\) since every nonidentity translation has zero diagonal.
Thus \(D(H)\) suffices for \(D(N)\).
The first-site pattern uses lamp indices \(1,q_j^{-1}\), and conjugation by \(q_j\) sends them to \(q_j,1\), exactly the second-site pattern.
Distinct colors make all initial projections disjoint, including for involutions or repeated generators.
The final projections permute them, giving unitarity.
In column \(s\) the indices become \(s^{-1},s^{-1}q_j^{-1}\), which give the colors at \(s,q_js\).
The permutation \(aP\) raises height by one, so each orbit has one vertex at each height.
A common uniform offset gives stationary finite intervals on all paths with crossing probability at most \(2/l\).
A nonzero integral multiple leaves every block support unchanged.

### Source coverage

I checked the relevant argument passages against [R348 v2](Yin_R_A0348_v2.md#finite-reconstruction), [R360](Yin_R_A0360_v1.md#exact-windows), [R410](Yin_R_A0410_v1.md#finding) and [R412](Yin_R_A0412_v1.md#finding).
I used the existing independent coverage of C511 for its construction and checked the pencil, trace normalization and divergence at the interface above.
L100 treats finite components with scalar Fourier coefficients for a split extension with abelian kernel.
I verified the groupoid ring and restricted action comparison in Lück, Sauer and Wegner, arXiv:0903.2925v2, Definitions 1.5–1.6, Theorem 3.1(3) and Section 3.4.
Their [Lemma 3.2, p. 8](../../literature/pdf/LSW10--arxiv-v2.pdf#page=8) also gives an approximation result under a common bound on the Gram norms.
C519 proves the moment assertion directly without such a bound.
These comparisons supply no external proof premise.
I found no unresolved substantive source input and did not assess novelty or repeat the foundational source proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0519_v1.md#decision-initial) | Open proposal of 2026-12-13T23:52 UTC with the declared inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0519_v1.md#statement) | Countable extension, subgroup bound, joint graph and partitions, generated ring, Gram limits, nullities and both tuple exclusions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0519_v1.md#argument) | Whole proof including (1)–(9), conditioning, random finite sections, cyclic coordinates, limit arguments and the infinite path example. |
| [Finding](#finding) | [C406 v2](../../claims/Yin_C_A0406_v2.md#finite-conjugacy-classes-and-the-amenable-case) | Locally finite torsion subgroup and twisting after obtaining a finite positive central sum. |
| [Finding](#finding) | [C418](../../claims/Yin_C_A0418_v1.md#approximation-in-operator-norm-and-arithmetic-of-the-ranks) | Class averages for the center expectation on finite sums. |
| [Finding](#finding) | [C466](../../claims/Yin_C_A0466_v1.md#a-rational-logarithm-approximation) | Polynomial majorants (2), including zero and the decreasing limit on the chosen interval. |
| [Finding](#finding) | [C511](../../claims/Yin_C_A0511_v1.md#decision-reviewed-noncanonical-transfer) | Size-ten integral pencil with infinite negative logarithm for the independent Haar coordinate. |
| [Finding](#finding) | [C470](../../claims/Yin_C_A0470_v1.md#the-endomorphism-and-the-trace-identity) | Clearing the central denominator once, with the ambient summed trace in C519. |
| [Finding](#finding) | [L100](../../ledger/Yin_L_A0100_v1.md#finite-components-in-a-symbolic-system) | Comparison with finite components and scalar lamp coefficients. |
| [Finding](#finding) | [LSW10](../../literature/pdf/LSW10--arxiv-v2.pdf#page=11) | ArXiv v2, pp. 2–3, 8 and 11–12, integral groupoid ring, approximation and Følner sections for the normal extension with amenable quotient. |

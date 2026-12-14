---
author: Yin
---

# Independent review of determinant losses from short integral lifts

## Finding

At 2026-12-14T12:56 UTC I independently reviewed for Yin the entire [C608 v1 candidate](../../claims/Yin_C_A0608_v1.md#decision-initial) dated 2026-12-14T12:54 UTC.
Its unfiltered Git blob hash was `3d8d09d61f0fd64ad3fd49da0f16dc03ce027833`.
I worked in a separate agent context and took no part in developing the proof.
I received the fixed input and scope without development dialogue, author defenses or prior findings on the candidate.
I formed my findings from the claim, the two contracts and the mathematical inputs before consulting the supporting R findings and a format example.

The argument establishes (1)–(4) with the stated inverse rings, common reducing subspaces and group and size quantifiers.
The proof of the fixed-size torsion-free conclusion (4) assumes failure of complex strong Atiyah.
The unconditional torsion-free family has growing size, and the unconditional scalar family uses torsion.
These results leave individual determinant class, the bounded-norm question and the truth of complex strong Atiyah unresolved.

### Prime selection and the two targets

Summing the upper bounds for the dyadic intervals through \(N/16\) gives \(\vartheta(N/16)\le N(\log 2)/8\).
In the central binomial coefficient the contribution of primes up to \(\sqrt N\) to its logarithm is at most \(\sqrt N\log N\), since each prime power contributes at most one to the exponent.
The remaining primes occur at most once and contribute at least \(N\log 2-\log(N+1)-\sqrt N\log N\).
Thus \(\vartheta(N)-\vartheta(N/16)\ge (1/2-(\log 2)/8)N>N/3\) eventually.
The same choice of \(h_N\) distinct primes works for both targets once \(\kappa>0\) is fixed sufficiently small.
The floor costs at most one prime and \(\log q\sim\kappa N\).

In [C465 (4)](../../claims/Yin_C_A0465_v1.md#a-rank-one-matrix-with-augmentation-four-times-the-identity) the relator row has dense range and annihilates \(W\), while the product of two injective factors in the first entry gives rank at least one.
The tensor range projection in C480 consequently has summed trace one, and \(S=V^*V\) has nullity \(d-1\) and augmentation \(16^{\log_2 d}I_d=d^4 I_d\).
The nonidentity labels of the augmentation differences have infinite order.
The Neumann argument still applies for fixed \(d\) and this new \(q\).
For \(M>\|F\|\), positivity and \(F\ge(d^4/q)I_d\) give \(\|I_d-F/M\|\le1-d^4/(Mq)<1\) for each \(N\).
The finite-index free abelian subgroup gives polynomial support growth, so Cauchy–Schwarz gives summability in the coefficient norm without a uniform inverse bound.

In the cyclic case \(S/m\) has trace \(1/m\), and \(F\) equals \(m\) there and \(m/q\) on the complement, giving a rational inverse.
The identity \((1-z^jv)-z^j(1-v)=1-z^j\) uses two elements of infinite order by projection to the new cyclic factor.
Thus each conjugation identifies infinite cyclic subgroups even in the case with torsion.
The HNN normal form embeds the preceding group at every step.
A cyclically reduced word of positive stable-letter length retains that property under positive powers, excluding new torsion in the first construction.
Each construction uses finitely many finitely presented factors and finitely many cyclic identifications for each \(N\).

### Supports and the random lifts

I checked C607 at unfiltered Git blob `0f71aa52063516ccc9a658d39b862e3d6dacbf86` against [R557](Yin_R_A0557_v1.md#finding).
All selected primes eventually exceed \(10000\).
In C607 each rectangle produces one edge label per incidence for fixed tip indices.
The normalizing factors in its (8) leave just two families of translates of those labels for each output position, one from the original product and one from its conjugate.
Restriction of scalars repeats intermediate indices without adding possible products.
This gives \(O(p^6)\) distinct products before cancellation, with \(O(p)\) terms per factor entry, width \(8p^6\) and \(t_p\asymp p^7\).

Since \(N/16<p\le N\), both \(t_*\asymp N^7\) and the uniform bound on \(t/t_p\) hold independently of \(\kappa\) once the set is nonempty.
In the scalar case \(2t_*\le D_N<4t_*\) and rounding down \((1-\epsilon/8)D_N\) still gives \(t\ge t_*\).
Restricting the repeated product to matching rows and columns preserves the diagonal identity.
The stable letter on the left and its inverse on the right conjugate the product, and each summand uses fixed outer group multipliers.
The number of summands depends only on the chosen target.
Concatenation adds the products without cross terms, proving (5) after the invertible scalar adjustment.
The binary digits preserve these support bounds and give (6) by summing \(2^j U_{p,j}V_p\) modulo \(p\).
Consequently \(b\ll\kappa N^7\) with constants independent of \(\kappa\).
Choosing \(\kappa\) sufficiently small gives \(b\le\epsilon at/32\) simultaneously and \(k\le(1+\epsilon/32)(1-\epsilon/8)D_N<D_N\) in the scalar case.

For each fixed output entry and product \(g\), a right coefficient at label \(h\) fixes its digit and intermediate position as part of its index.
The left entry is then fixed, and the only possible left label is \(gh^{-1}\).
Collection before taking digits makes its coefficient zero or one.
Thus no random variable is used twice in the coefficient of \(g\), even if the same variable contributes to other products or entries.
The lift of \(f\) has mean zero and variance \(f(p-f)\le p^2/4\), including the deterministic zero when \(f=0\).
Across all labels of one entry there are \(O(N^6\log N)O(N^2)\) pairs.
Their variances sum to \(O(N^{10}\log N)\) by independence within each label.
Cauchy–Schwarz over the \(O(N^6)\) labels and expectation gives \(O(N^8\sqrt{\log N})\) for the mean coefficient norm per entry.
Summing over \(O(N^{14})\) entries gives (7) for a single realization per prime.
No simultaneous pointwise upper bound on the individual entries is needed.

### Integrality, inverse and logarithm

Modulo each \(p\mid q\), only \((q/p)L_pR_p-y\otimes I_t\) survives in \(qZ\), and this vanishes by (6).
Squarefreeness gives integrality coefficient by coefficient.
Eliminating with the two shears having off-diagonal entries \(-LP^{-1}\) and \(-P^{-1}R\) gives \(\operatorname{diag}(P,-F\otimes I_t)\), proving the specified two-sided inverses.
The pivot costs \(O(N^8)\) and the off-diagonal blocks cost \(O(N^{16})\).
The product terms in \(Z\) cost \(O(h_N N^{21}\sqrt{\log N})=O(N^{22}/\sqrt{\log N})\), and \(F\otimes I_t\) costs \(O(t)\).

On the kernel of \(S\otimes I_t\), the stacked map with rows \(R,L^*\) loses at most \(2b\) dimensions on passing to its kernel.
This leaves at least \((1-\epsilon/8)at\ge(1-\epsilon/4)k\).
On this space with zero first component, the two upper components and both \(LP^{-1}R\) and its adjoint vanish.
The two operators therefore act by \(-c/q\), so the corresponding singular value is positive.
For the summed trace the two shear logarithms vanish by bounded multiplicativity and unitary conjugacy to their inverses.
All factors are invertible, so there is no zero atom in this calculation.
The lower bound \(F\ge(c/q)I_a\) gives \(\mathcal P(A)\ge-at\log q\ge-k\log q\).
Conversely the common space contributes at most \(-(1-\epsilon/4)k\log q+O(k)\) and the complement at most \(O(k\log N)\) by the coefficient norm.
Since \(\log q\sim\kappa N\), this proves (9) and the bounds in (1), including the rate in \(k_N\).

The \(D_N-1\) nontrivial binary characters suffice in C478.
Their orthogonal projections are conjugate, so the resulting matrix units preserve adjoints, have coefficient norm one and become integral upon multiplication by \(D_N\).
The complementary corner supplies the identity, and the inverse is \(D_N^{-1}(1-f_0+\Phi(A^{-1}))\).
Each diagonal unit has trace \(1/D_N\) and the off-diagonal units have zero trace.
Thus the common projection has trace at least \((1-\epsilon/4)(1-\epsilon/8-1/D_N)\ge1-\epsilon\) eventually, with eigenvalue \(-mD_N/q\).
Scaling adds \(\log D_N\) to \(\mathcal P(A)/D_N\), so (9) and \(k/D_N\gg1\) give linear loss.
Scaling the coefficient bound costs \(O(N^7)\), giving (2).
The torsion-free groups qualify individually for the same \(U\), while the scalar groups embed in the recursively presented free product of all finite presentations and thence in the same finitely presented \(G\).
Right cosets replicate the actions and preserve the identity trace, and inclusion preserves the coefficient norms and both kinds of inverse.

### Real budgets and fixed size

For \(e=22,29\), dyadic rounding keeps \(N\) within a factor two of the proposed value and gives \(\log N\sim(\log x)/e\).
Thus \(N^e/\sqrt{\log N}\le(\sqrt e+o(1))\gamma^e x\), allowing a fixed sufficiently small \(\gamma\) for every large real budget.
This proves (3).

The half projection required by C500 is available under any complex rectangular failure by [C491](../../claims/Yin_C_A0491_v1.md#argument) and the [selected case of C414 (4)](../../claims/Yin_C_A0414_v1.md#a-computable-list-of-expressions-for-projections), including irrational initial nullity.
Its expression can be fixed before choosing \(N\).
With \(\epsilon=1/4\), the fraction in C500 (1) after subtraction is at least \(3/4-1/32=23/32\).
The threshold \(Ck_Nd^4/q\) has logarithm \(-\kappa N+o(N)\), while \(H(k_N)\asymp H(N)\) and the additive \(O((1+\log k_N)^2)\) cost fits the norm bound.
Only positive singular mass is used, and the positive logarithmic part is \(O(h\log N)=o(N/H(N))\) for the fixed \(h\).
This proves the stated loss even if the negative integral is infinite.
The countably many support groups have a countable torsion-free restricted direct sum.
With trivial central subgroup the two free lists of C414 are detected by projection onto the free factor, giving the HNN embedding with two generators and no word-problem assumption.
The same \(J,h\) therefore work after dyadic rounding for all large \(x\).
Using \(H(N)\le H(x)\) gives (4), whose ratio to \(x^\alpha\) diverges for every stated \(\alpha<1/22\).

### Sources and limits

I found no missing substantive source or attribution for these uses.
I reused R557 for the geometry and interpolation, and R421 and R422 for the HNN normal form in Diekert and Weiß, arXiv:1307.8297v3, pp. 22–25.
The fixed embeddings use the inspections of Chiodo, arXiv:1107.1489v4, Theorems 2.2 and 3.9 in R420 and R355.
Multiplying the normalized logarithm by the matrix size restores the summed trace in the [finite tracial product calculation](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation).
I checked the applications against these records and the fixed project arguments without a new audit of the external proofs.
The earlier C479 dimensions serve as comparison only.
This finding concerns existence and estimates and makes no Task completion decision.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0608_v1.md#decision-initial) | The open decision of 2026-12-14T12:54 UTC and its selected inputs at the revision above. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0608_v1.md#statement) | All of (1)–(4), the inverse rings, reducing projections, common primes, group and size quantifiers and the conditional implication. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0608_v1.md#argument) | Whole proof including (5)–(9), the support and variance counts, integrality, both embeddings, real budgets and the conditional threshold. |
| [Finding](#finding) | [C607](../../claims/Yin_C_A0607_v1.md#statement) | The prime range, groups, central elements, (1)–(2), dimensions and supports before cancellation as checked in [R557](Yin_R_A0557_v1.md#finding). |
| [Finding](#finding) | [C480](../../claims/Yin_C_A0480_v1.md#decision-reviewed-torsion-free-loss) | Prime estimate, tensor target, cyclic conjugations, summable inverse, elimination and summed logarithm as checked in [R422](Yin_R_A0422_v1.md#torsion-free-polynomial-loss). |
| [Finding](#finding) | [C478](../../claims/Yin_C_A0478_v1.md#decision-reviewed-scalar-loss) | Character matrix units for any power of two exceeding the size, trace, norm, inverse and universal embedding as checked in [R420](Yin_R_A0420_v1.md#scalar-determinant-loss). |
| [Finding](#finding) | [C413](../../claims/Yin_C_A0413_v1.md#recursive-torsion-free-quotients-and-two-fixed-words) | The single finitely presented torsion-free target for finitely presented torsion-free inputs as checked in [R355](Yin_R_A0355_v1.md#conjugacy-orbit). |
| [Finding](#finding) | [C500](../../claims/Yin_C_A0500_v1.md#decision-reviewed-fixed-size-loss) | The hypothesis, uniform constants, positive mass and norm in (1), and countable two-generator embedding as checked in [R443](Yin_R_A0443_v1.md#finding). |
| [Finding](#finding) | [C479](../../claims/Yin_C_A0479_v1.md#decision-reviewed-torsion-free-factorizations) | Earlier dimensions for comparison and the underlying rectangle and HNN steps in C607 as checked in [R421](Yin_R_A0421_v1.md#modular-factorizations). |
| [Finding](#finding) | [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) | Summed trace, omitted zero, coefficient norm and the scope of the lower-bound questions. |
| [Finding](#finding) | [A0001](../../tasks/Yin_T_A0001_v1.md#contract) | Complex coefficients, arbitrary rectangular matrices and all torsion-free groups. |

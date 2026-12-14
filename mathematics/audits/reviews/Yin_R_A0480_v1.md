---
author: Yin
---

# Independent review of finite-rank changes and finite elementary abelian extensions

## Finding

At 2026-12-14T01:39 UTC I independently reviewed for Yin the entire [C537 v1 candidate](../../claims/Yin_C_A0537_v1.md#decision-initial) of 2026-12-14T01:34 UTC.
Its unfiltered Git blob hash was `d7fbd7daa470ccd4cf486e03186e3b8db82184fc`.
I worked in a separate agent context and took no part in developing the proof.
I received the locator, hash, review scope and notice that C535 and C536 were open, without development dialogue, defenses or prior findings on the proof.
I formed my first findings from the candidate, the contracts, the arguments of its inputs and the source passages before consulting earlier reviews.
I checked the required portions of [C535 v1](../../claims/Yin_C_A0535_v1.md#decision-initial) and [C536 v1](../../claims/Yin_C_A0536_v1.md#decision-initial) directly at unfiltered Git blob hashes `d6063a4db6f40bb7de15df50742dba9ee964c096` and `0b46efadbceed21035f94f2b33a6d0f2364669fc`, respectively.
The other fixed project arguments cited below were in the checkout at commit `e65609141e8903b28c2f40cb274c34a138c2c783`.

**Verdict.** I found no mathematical gap in the statement or argument of C537 at these inputs.
The forward trace construction, the finite-index passage and the transfers use the stated failure of complex strong Atiyah for torsion-free groups.
The uniform family conclusion for these forward constructions also assumes individual integral determinant class on all torsion-free groups.
The reverse embedding and the restriction assertions need neither assumption.
This finding covers the indicated uses of C535 and C536 and leaves adoption of those inputs to their own decisions.
It gives no general equivalence of (1) and (2) and no resolution of [A0006](../../tasks/Yin_T_A0006_v2.md#contract).

### The map and its finite kernel

Each unequal row of \(A_g\) and \(P_g\) contributes exactly two points to \(gD\triangle D\).
There are finitely many such rows because a basis for the image of the difference has finite total support.
The countable union of translates suffices even for an uncountable algebraic dual.
For the quantitative estimate, the invariant function from C531 differs from the indicator by an \(\ell^2\) vector.
Removing the invariant component of this vector preserves invariance of the function.
The remaining vector has squared norm at most \(2r/\kappa^2\) by the displacement inequality on the orthogonal complement.
Every mismatch after thresholding contributes at least \(1/4\) to this squared norm, giving C536 (3) and hence (7).
This uses output supports, without a bound on the number of changed columns.

Transport preserves fiber cardinalities, so assigning zero off the singleton fibers respects equivariance.
Every changed functional costs at least one point of \(D'\triangle D\).
Subtracting \(F\) times the second output from the first is invertible on the algebraic direct sum even for infinite rows of \(F\).
The remaining finite square block gives equal kernel and cokernel dimensions and the support estimate for \(Tw\).
Once such a \(T\) is given, no further step uses FW.

Applying \(T\) to \(A_gj(v)-j(P_gv)\) gives zero, and composition gives (8).
Restriction of (9) to \(V\) therefore gives \(D_{gh}\).
The displayed inverse restricts to \(D_{g^{-1}}\) by (8) at \(gg^{-1}\).
Every fiber is a translate of the maps \(mq\), so the group is countable with kernel of order \(p^{d^2}\), including the trivial kernel for \(d=0\).
Conjugation on that kernel gives \(L_gm\bar P_g^{-1}\).
In the product \(\iota(m)(gh,B_{gh})\) the extra term is \(mqP_{gh}\), explaining the right factor \(P_{gh}^{-1}\) in (10).
All changes of normalized lifts are of the form \(a_gqP_g\), giving exactly the indicated coboundary and splitting criterion.
The correction \(L_g\widetilde\ell-\widetilde\ell P_g\) for a changed linear section satisfies (9) additively by cancellation, vanishes at the identity and is reversed by negating \(\widetilde\ell\).

### The representation and the quotient

The action on \(W_P\oplus U\) has C535 (4) with actor \(E\), permutation through \(\eta\) and lower row \(B_g\).
I checked C535's construction for arbitrary such rows.
On the dual, the transformed functional in its (11) evaluates on the transformed vector to \(y(w)+a(u)\).
Thus the indicated permutations of the dual indices and translations of the digit tuples compose correctly.
Rotations of the positive blocks implement the translations on the first nonconstant blocks of C529 (5).
They fix the reserved pair and the separate matrix lines.
Permuting the shift symbols together with their conjugates implements the action even for infinitely many translated coordinates.
The free product acting on the bit groups and both successive semidirect products are torsion-free by reduced words and projection to their torsion-free quotients.

The bounded coefficient of a lift in (2) belongs to the kernel von Neumann algebra and commutes with the bit and matrix groups, on which that kernel acts trivially.
The resulting covariance gives C535's representation law.
The common corner has trace \(1/4\), and removing the invariant line of the cyclic matrix retains proportion \((p-1)/p\).
Independence of the actor kernel gives \(t_0=s(p-1)/(4p)\).
The sum of the powers of the compressed cyclic matrix from exponent zero through \(p-1\) vanishes, also for \(p=2\).
For a nonzero lamp, either the digit evaluation is uniform on each diagonal block or the nonzero \(U\)-entry has uniform evaluation across the equally weighted dual indices.
For a nonidentity actor the support excludes the identity.
This verifies the regular trace and support used in C537.

On \(V\oplus U\) every \(mq\) vanishes on the first coordinate.
Equation (8) makes the map to \(G\) a homomorphism, with \(j(v)+u\) determining both coordinates and kernel exactly \(M\).
Normality makes the finite average commute with the representation, and group multiplication makes it a selfadjoint projection absorbing every kernel unitary.
Each lifted coset contributes one identity term precisely for the trivial coset, giving \(t=t_0/p^{d^2}\).
All the labels project to the same element of \(\Gamma\), proving the specified grading.
Tensoring (1) with a full grading of \(\Gamma\) also gives the claimed quotient grading because stripping a lift leaves a product of rational coefficients on the two kernel factors.
For torsion-free \(\Gamma\) its identity cover has trace one.

### Finite index and central quotients

Full grading passes to products by the separate kernel inclusions and to a subgroup by using its full preimage, retaining the same kernel.
Right coset decomposition preserves and reflects actual inverses in this use of C373 v3.
For the finite-index argument C529 supplies full grading of the finite symmetric group by one lamp step.
In \(J_0^X\rtimes J_1\) the kernel of the product cover is \((\ker\rho_0)^X\times\ker\rho_1\), writing \(\rho_0,\rho_1\) for the two covering maps.
The tensor unit is invariant under the permutation and the second kernel commutes with the first factor.
Consequently \(Z_\sigma V(f)=V(\sigma f)Z_\sigma\), the common unit has trace \(\tau(e_0)^{|X|}\tau(e_1)>0\), and removal of any lift \(kj\) gives \(V(f)k^{-1}(Z_\sigma j^{-1})\) in the rational division closure of that kernel.
Projection onto \(J_1\) excludes torsion outside \(J_0^X\).

At coordinate \(abx\), the two factors \(s_{abx}^{-1}a s_{bx}\) and \(s_{bx}^{-1}b s_x\) multiply to \(s_{abx}^{-1}ab s_x\).
An element acting trivially on the cosets is recovered at \(H\), so no normality of \(H\) is needed.
This also handles a torsion-free finite-index subgroup using its identity cover.
The action on \(M\) has finite image.
Over its kernel the extension is central, and the kernels of the quotient maps indexed by a dual basis intersect trivially inside \(M\).
For \(M=0\) the stated torsion-free base suffices directly.
Thus the cyclic extensions required in the statement suffice without any assertion that they all possess full grading.

### Reverse direction

The normalized factor set makes \(D_g b_1=0\) consistent.
On \(b_k\), the identity \(h b_k=b_{hk}-b_h\) gives exactly the cocycle difference required by (11), so the new linear maps form an action.
The first coordinate in (12) multiplies by \(b_g+g b_h=b_{gh}\), and the second picks up the factor \(\alpha(g,h)\) in the correct order.
The \(U\)-entry and \(g\) recover the element.
Changing to \(a_gs_g\) subtracts \(a_g\) from this entry and adding \(\ell(b_g)\) restores it, with the same shear intertwining the two actions.

The regular module is the direct sum of its augmentation ideal and the line of \(\delta_1\) as vector spaces, even for finite groups in characteristic dividing their order.
The image of the difference on \(V\oplus U'\) is contained in the \(d\)-dimensional copy of \(U\).
The remaining line adds at most one dimension, proving (6) without requiring an invariant complement in \(U\).
The displayed \(T\) discards exactly \(U\) and has trivial cokernel action.
With the specified \(B_g\), the difference \(B_gP_h+L_gB_h-B_{gh}\) kills \(V\oplus U'\) and takes \(\delta_1\) to \(\alpha(g,h)\).
Precomposition by \(P_{gh}^{-1}\) preserves this value since \(P_{gh}^{-1}\delta_1-\delta_1\in V\).
For \(d=1\) evaluation at the class of \(\delta_1\) identifies the kernel, action and entire factor set, yielding the asserted isomorphism.
The embedding commutes with projection onto \(\Gamma\), so restriction preserves each stated trace or support condition.

### Transfer of determinants and coefficients

Equation (1) identifies the Gram matrix of the group unitaries in the normalized trace Hilbert space with that of the regular basis.
Their span generates the algebra, so the resulting unitary intertwines left multiplication and gives a normal embedding.
For bounded group-ring matrices the positive singular measures scale by \(t\), and extension by zero adds mass only at zero.
An actual corner inverse is obtained by adding the identity on the complement, inverting and compressing.
Equivalently, Schur elimination and subtraction of the pivot rank give the same multiplier for each successive operand and output of a rational expression.
This keeps every required inverse defined.

The finitely many group letters in an integral matrix image generate a torsion-free subgroup preserving the actual inverse gates.
C516 (1) bounds \(tL_-(A)\) by the negative logarithmic integral of an integral matrix there.
If the former is infinite, C461 gives the asserted injective integral Gram matrix, possibly on a different torsion-free group.
Restriction to the finitely generated support subgroup preserves its spectral measure.

For a scalar \(\lambda\) in \(D_{\mathbb Q}(G)\), take the finitely generated torsion-free subgroup of the covering group generated by the letters realizing \(\lambda e\) and \(e\).
Both coefficients of \(\lambda e-ze\) have rational realizations there.
The rank equals zero just at \(\lambda\), since \(t>0\).
After adding the fixed Schur pivot rank, C497 (2) defines that singleton over \(F_{\rm tf}\), so the coefficient of degree \(a-1\) in its monic defining gcd \((z-\lambda)^a\) gives \(\lambda\in F_{\rm tf}\).
For a square output over \(kG\), a nonzero affiliated kernel at \(\lambda\) survives in the corner, hence in the full ambient algebra after subtracting \(\lambda\) there.
C497 part 2 gives algebraicity over \(kF_{\rm tf}\).
When \(k=\overline{\mathbb Q}\), a transcendental eigenvalue therefore forces \(F_{\rm tf}\not\subseteq\overline{\mathbb Q}\), giving the stated obstruction by part 3 under the failure hypothesis.
With the additional determinant hypothesis, the same rank comparison on every finite power, with multiplier \(t^n\) on the \(n\)-fold product, gives the C491 and C489 transfer used in C529.
For bounded torsion all algebraic approximations take place on the fixed group with the same closed rank lattice.

### Marked families

The common lower bound on \(\kappa\) and upper bounds on \(r\) and the marked support sizes bound \(d\), \(p^{d^2}\) and \(|\operatorname{supp}Tw|\) uniformly for fixed \(p\).
Although \(j(Tw)\) may have large support, \(w-j(Tw)\) is a single element of the bounded finite space \(U\).
Thus C535 (11) needs boundedly many digits and matrix units, and the translations are implemented by the group action.
The assumed formulas cover the marked lifts and every term of the kernel average.
Consequently one has a finite list of formula patterns and a finite set of positive traces.

For each pattern, C529's fixed integral template comparison bounds the negative logarithmic integral, including singular evaluations, giving the lower bound with zero omitted.
Along a further subsequence the finitely many ambient letters have a torsion-free marked limit.
C491 gives convergence of bordered ranks, hence persistence of inverse gates and convergence of expression ranks.
The two spectral cutoffs in C529 apply first by convergence of the nullity of the graph equations and then by constant trace of the graph projection.
Its lower left block is half the word operator, so word traces converge.
Equation (1) alone identifies their normalized limits with the regular word traces of the limiting marking.
This identifies the limiting ranks by spectral measures, independently of the chosen subsequence, without a realization assumption on that marking.

### Source coverage and limits

I checked Milne's *Class Field Theory*, version 4.03, Chapter II, Example 1.18(b), Remark 1.21 and the splitting module in the proof of Theorem 3.11.
The factor is on the left of the product lift.
For (10), \(B_gP_g^{-1}\) lifts \(D_gP_g^{-1}|_V\), and its coboundary for \(g\cdot B=L_gBP_g^{-1}\) is exactly \(\beta(g,h)q\).
Milne uses a finite group and free abelian symbols with \(x_1=\alpha(1,1)\).
Normalization gives \(x_1=0\) here and the direct calculation on the basis verifies the countable, characteristic \(p\) version.
No conclusion of Tate's theorem or cohomological classification is needed.

I checked Cornulier's definition of FW and the finite coset induction in the cited edition.
The coordinate \(s_{ax}^{-1}a s_x\) is the factor in the decomposition of \(a s_x\) over the chosen transversal.
The normal-subgroup case also matches the wreath embedding attributed to Ols15 in [C377 v5](../../claims/Yin_C_A0377_v5.md#the-same-cocycle-and-the-new-analytic-target) after changing the action convention.
The calculation above checks the general subgroup case directly.
I found no missing substantive source input.
I used the earlier independent findings below only at the indicated interfaces, with direct verification of the coset and FW arguments in the current C531 text.
I did not re-audit the underlying source proofs, review the unrelated assertions of C535 and C536 or assess novelty.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0537_v1.md#decision-initial) | Fixed proposal, six declared dependencies and source support at the hashes and scopes above. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0537_v1.md#statement) | All quantifiers of (1)–(6), the three grading and trace requirements, cyclic reduction, reverse assertions, transfers and marked families. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0537_v1.md#argument) | Whole argument through (7)–(12), including changes of sections, finite kernel averaging, finite-index construction, rational coefficients and marked limits. |
| [Finding](#finding) | [C535](../../claims/Yin_C_A0535_v1.md#argument) | The common digit and matrix construction, the finite invariant subspace case (4), (5), (11), and the transfer using only the regular trace. |
| [Finding](#finding) | [C536](../../claims/Yin_C_A0536_v1.md#correcting-a-commensurated-subset) | Equation (3) for the action on the countable union of translates of the coordinate graph. |
| [Finding](#finding) | [C529](../../claims/Yin_C_A0529_v1.md#argument) | Equations (2), (2a), common corner and finite symmetric group, subgroup restriction, transfers and the fixed-formula comparison, with [R472](Yin_R_A0472_v1.md#finding). |
| [Finding](#finding) | [C531 cosets](../../claims/Yin_C_A0531_v1.md#group-constructions) | Coset multiplication and target coordinate in the induced action. |
| [Finding](#finding) | [C531 FW](../../claims/Yin_C_A0531_v1.md#property-fw-and-torsion) | Definition, bounded orbit and invariant function used by C536, compared with [R474](Yin_R_A0474_v1.md#finding). |
| [Finding](#finding) | [C373 v3](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Inclusion, right cosets and reflection of actual units, with [R275](Yin_R_A0275_v1.md#exact-one-sided-criterion-over-the-actual-subgroup-division-ring). |
| [Finding](#finding) | [C497](../../claims/Yin_C_A0497_v1.md#statement) | Torsion-free field, singleton rank locus, rational eigenvalues and conditional determinant obstruction, with [R439](Yin_R_A0439_v1.md#finding). |
| [Finding](#finding) | [C12](../../claims/Yin_C_A0012_v1.md#rational-expressions-and-explicit-polynomial-schur-realizations) | Constant pivots for the scalar pencil and rank subtraction at actual inverses. |
| [Finding](#finding) | [C164](../../claims/Yin_C_A0164_v1.md#independent-projections-at-the-lamps) | Trace Hilbert space identification used in C535. |
| [Finding](#finding) | [C516](../../claims/Yin_C_A0516_v1.md#regular-closure-and-scalar-extension) | Integral comparison (1) through C529. |
| [Finding](#finding) | [C461](../../claims/Yin_C_A0461_v1.md#statement) | Torsion-free injective Gram implication. |
| [Finding](#finding) | [C491](../../claims/Yin_C_A0491_v1.md#statement) | Part 3 under failure of complex integrality and individual determinant class. |
| [Finding](#finding) | [C489](../../claims/Yin_C_A0489_v1.md#statement) | Direct powers and the algebraic rank comparison. |
| [Finding](#finding) | [C448](../../claims/Yin_C_A0448_v1.md#individual-finiteness-forces-uniform-bounds) | Uniform bound for the fixed integral template including singular evaluations. |
| [Finding](#finding) | [MSY23](../literature/MSY23/Yin_U003.md#definitions-47-and-410-two-closures-in-one-ambient-algebra) | Actual scalar inverses for division closure in the chosen ambient algebra. |
| [Finding](#finding) | [Mil96](../../literature/pdf/Mil96--v4.03.pdf#page=74) | Version 4.03, Chapter II, pp. 65–66, Example 1.18(b) and Remark 1.21 for section factors and the lifted cochain. |
| [Finding](#finding) | [Splitting module](../../literature/pdf/Mil96--v4.03.pdf#page=93) | Chapter II, p. 84, proof of Theorem 3.11 for the formula on free symbols. |
| [Finding](#finding) | [Cor16](../../literature/pdf/Cor16--arxiv-v2.pdf#page=2) | ArXiv v2, Definition 1.A.1, pp. 1–2 and Section 4.F, p. 27, for the induction convention. |
| [Finding](#finding) | [A0001](../../tasks/Yin_T_A0001_v1.md#contract) | The failure hypothesis for complex coefficients and torsion-free groups. |
| [Finding](#finding) | [A0005](../../tasks/Yin_T_A0005_v1.md#contract) | Fixed denominator in the bounded-torsion implication. |
| [Finding](#finding) | [A0006](../../tasks/Yin_T_A0006_v2.md#contract) | Summed trace, zero omission and conditional lower bounds only. |

---
author: Yin
---

# Uniqueness on the original positions and descent of the division closure

## Finding

At 2026-12-27T09:45 UTC I independently reviewed for Yin the complete [statement](../../claims/Yin_C_A2060_v1.md#statement) and [argument](../../claims/Yin_C_A2060_v1.md#argument) of [C2060 v1](../../claims/Yin_C_A2060_v1.md#decision-initial).
I worked in an isolated agent context outside proof development.
I formed my mathematical judgment from the fixed text, the [A0003 v3 contract](../../tasks/Yin_T_A0003_v3.md#contract) and the necessary mathematical inputs before consulting the selected decisions and review findings for the dependencies.
I received no development discussion, author defense or prior verdict on C2060.

**The argument proves (2), (3), the equivalence of the universal marking assertion with (4), and the stated tests for descent and complete deletion.**
In particular, the first equality of (3) holds without any descent assumption.
The universal truth of (4) and closure of the rank residues under negatives remain undecided.
This finding gives no completion decision for A0003.

### The two graphs and the boundary

At a junction of consecutive steps \(s,t\) in a simple cycle, right translation by the inverse of the junction vertex puts the two neighbors at \(s^{-1},t\).
The complementary path connects them after puncturing, including the case of coincident neighbors.
Thus the free symbols in the substitution cancel between consecutive edges, leaving a conjugate of a product in a single copy of \(K_C\).
That product is the identity by telescoping the \(h_\alpha\) in \(G\).
Removing closed subwalks handles every relation, and reversal gives the inverse substitution even with repeated positions.
Tree paths recover the free symbols, so substituting in \(h_\beta^{-1}s h_\alpha\) recovers each factor generator.
This proves both inverse identities in (2).

The normal form in (2) separates \(h_\alpha K\) for different types in one component.
At \(h_\alpha g\) the directions of the incident edges in \(\mathcal Y\) all lie in the branch \(\alpha\) after translating to the identity.
A simple path between distinct neighbors avoiding the vertex closes to a cycle through it.
The junction rule puts each successive step in the required type of \(\mathcal Y\), with group coordinate updated by \(k_s\) or its inverse.
This gives detours inside \(\mathcal Y\), with a uniform radius by finite degree and finitely many orbits.
Tree moves and the based loops generate all vertices from \((o,e)\).

The commutator on \(\Theta(z\otimes r)\) has tensor \(\Psi_s(z\otimes r)\) by traciality.
The fraction equation gives \(-\delta u\) after outer division, so negating all tensors gives the sign used in the proof.
Minimal right factors span the adjoints of the prescribed range vectors before division.
Clearing a finite list of left variations by a common left unit and restoring the common right denominator preserves nonzero variations.
Conversely the common positive contraction of C2054 clears both sides, since \(czz^*c,cz^*zc\le c-c^2\) for every included factor.
For the rank-two alternative, \(W=\operatorname{span}\{w,wu\}\) has the left support of \(w\), making \(w\) a unit by finiteness.
Multiplying the two legs of the boundary gives \(w(ut-b)=0\), so \(b^*=t^*u^*\) and full left support of \(Z\) makes \(t\) a unit.
Conversely both cleared pairs are independent for nonscalar \(u\), both ranges contain \(c\), and \(w=c\) passes the wedge test.
These calculations and the recovery of \(D_G\) from the injective endpoint system use no connectivity hypothesis.

After clearing, the commutator of the branch projection with \(\rho_s\) vanishes on all basis vectors except possibly \(\delta_e,\delta_{s^{-1}}\), with outputs \(\mathbf1_{\beta=\eta}\delta_s,-\mathbf1_{\alpha=\eta}\delta_e\), respectively.
The trace test therefore pairs the negative vertex sum with
\[
             x\otimes y\longmapsto\tau(bx)\tau(ya).
\]
Here \(\tau(ras)=\tau(sra)\) gives the target term and \(\tau(bzs)\) the source coefficient.
Group Fourier coefficients separate both finite spans, so each vertex sum vanishes separately.
This retains both contributions of a loop.
The source and target changes in (5) use \(s h_\alpha=h_\beta k_s\), and telescoping a path cancels exactly the two terms at every internal junction.

### Restriction to one factor

For \(u\in\mathcal E_{\mathcal A}\cap U_K\), regular descent gives \(u\in R_K\).
The balancing relations of C131 v1 over \(\mathbb CK\) expand into the \(k_s\) by the product and inverse formulas.
Expanding the corresponding loops puts the full \(\delta u\) at the root and zero elsewhere.
For nonscalar \(u\) the root endpoints then span \(1,u\) by independence of the two first factors.
A member of the left kernel of \(J\) gives a variation with zero boundary after undoing (5), so (1) and independence within each position kill all its entries.
Since \(J_1=-J'v_{\rm tail}\), the same holds for \(J'\).
A nonzero kernel projection of \(J'(J')^*\) over \(K\) would annihilate \(J'\) on the left by positivity.
Successive scalar Gram pivots therefore give a right inverse of \(J'\) over \(D_K\).
The row \(z'J'=(-1,0,\ldots,0)\) recovers \(z'\) over \(D_K\), and \(z'J_1=u\).

### Realization of the prescribed vertex sums

For trivial \(K\), moving numerical entries of \(W\) across the tensor sign makes the total zero, so leaf elimination on the tree gives existence and uniqueness.
When one \(k_s=k\) generates nontrivial \(K\), (6) writes the total as a sum of balancing differences for entries of \(W\).
Sums, products and inversion of units preserve membership of these differences in \(\operatorname{im}\Psi_k\).
A nonzero kernel tensor would clear to a nonzero finite-rank operator commuting with the infinite shift, whose finite-dimensional invariant range would contain an eigenvector.
Square summability along each orbit rules this out.
Thus the single edge fixes the total uniquely and the tree realizes the residual data.

For the other cases, the finite support exclusion for \(d,hd\) makes \((v,d,hd)\) independent.
Replacing \(hd\) by \(v-hd\) preserves independence, and \(Ap=Wv=v,\ lA=0\).
The auxiliary equations and numerical pivots in (8) preserve invertibility for every right side.
Any subset of rows of the remaining invertible system factors through the numerical span of its pairs, so this span has dimension at least the number of rows by summed trace rank.
The selection argument of C2054 therefore applies unchanged.
After row reversal and the numerical change of variables, replace each unknown \(x_i\) by \(x_i-F_i p\) when the right side contains \(a_i F_i p\).
The remaining right sides are numerical forms in \(p\).
Independence in (7) forces full row rank of \(\gamma\).
Normalizing its chosen minor changes \(l_\alpha\) contragrediently, preserving each tensor and \(lA=0\).

For (9), take \(N\) larger than the absolute values of all nonzero exponents occurring as differences \(g^{-1}g'=h^r\) on the finite support set.
Coefficients of \(q(1-h^N)\) sum to zero on every \(g\langle h^N\rangle\), hence vanish if supported on the chosen finite set.
A finitely supported \(q\) fixed by right multiplication by \(h^N\) is zero.
Thus the \(gt\) are independent and their span separates from the uncorrected terms even for affiliated inputs.

A multiplier \(b_i'a_i\) equal to a power of one generator would make one of its two distinct generators redundant.
The term \(b_j'a_j^2\) cannot be a power of \(a_j\) for the same reason.
Equality with \(a_{\bar c}\) at \(j_c\) would give redundancy or \(a_j^2=e\).
The finite forbidden translates and finite balls can therefore be avoided successively in the infinite group \(K\).
The detours avoid all other deletions by separation, leaving a connected graph containing the root and every required target vertex for \(R_i\).
At a fixed type the missing coefficient indexed by \(a_j^2 w_{j,a_j^2,\alpha}\) detects only the leading term of \(P_j\).
No single letter can equal that square.
Next the chosen coordinate columns of \(\gamma\) isolate the barred coefficients at \(a_{\bar c}\) for \(j_c\), even if several barred letters agree.
The coefficients at \(a_j,e\) then kill \(Y_j,X_j\), respectively.
Equations (7) and (9) finish independence within each type, which suffices because the trace test separated the vertices.

After the two trees, besides \(p,t\) there are \(m+2n+(n+m)\) unknowns, exactly the number of rows in (12).
The coefficients expressing \(R_i\) on the tree agree as group-ring identities before multiplication by \(t\), by (9).
They therefore remain valid for arbitrary \(\widetilde t\in U\).
Inverting the two letters gives \(q=L\widetilde f\) on the states and \(q_{\rm out}=\gamma\widetilde f\) on the outputs.
Thus \(L(\widetilde X-\widetilde f)=\beta\widetilde p\) and \(\widetilde v=A\widetilde p\).
Zero inputs give zero solution, proving square invertibility of \(J'\) by finiteness.
Arbitrary inputs show that \(z'J-b\), supported on the input columns and annihilating the solutions by \(lA=0\), vanishes.
Reversal multiplies a row by the unit \(-k^{-1}\) and exchanges its endpoint forms.
Every allowed variation after grouping lifts to the tested forms, so the vertex equations give \(yJ=0\), hence \(y=0\).

### Projections and residues

In (13) the numerical expansion of the solution at \(c=1\) has full column rank because the entries span the chosen basis.
The numerical rows vanish on its entire image, and every old solution is that at \(1\) multiplied on the right by \(c\).
Injectivity of the expansion gives precisely \(vU\).
The row \((u,-1,0,\ldots,0)\) annihilates this module, so right multiplication by \(P^\dagger P\) fixes it.
Along a path for \(h_\alpha\), (5) gives opposite copies of \(z_i h_\alpha\otimes C_i v\) at the two ends.
Consequently \(l=z_C P_C\), with no residual tree term.

The first coordinate identifies the common kernel with \(U\), of summed trace one.
A scalar row killing the expected support kills the projection by faithfulness, hence kills \(v\) and is zero.
For nontrivial proper \(K\), the two bounded blocks over the free factors thus satisfy the two-row identity in the proof of C158 v2 (7) with \(Q=I_m\).
It gives
\[
              1=(m-\operatorname{rk}P_C)+(m-\operatorname{rk}P_B)-m .
\]
The second block supplies the negative residue of the first.
C1985 (4) gives \(W\) over \(D_G\), and the subgroup representation puts it over \(M_K\).
Descent now gives (6).
A trivial factor has no nonidentity rows, and for \(K=G\) the graph projection is rational since \(v_1=1\).
For \(u\in D_K\) the same graph formula over \(K\) suffices on this component alone.
Combining the disjoint edge sets and undoing (5) proves (3), including scalars, empty data and identity positions.

The fixed-factor test uses C1985 (4) in one direction and part 3 of its intersection theorem in the other.
The second factor's residue is also available on \(G\), and a rational kernel projection gives the relative inverse by Gram inversion.
A failed projection entry therefore lies in \(D_G\setminus\mathcal E_{\mathcal A}\).
Regularity of \(D_K\) suffices by C158 v2 (2).

For two nontrivial factors, adjoining all length-two steps inside each connects the respective original neighbors after puncturing.
Left steps preserve the factor of the last syllable until the identity is reached, and canceling earlier syllables connects each word to that factor.
This realizes exactly the two loop components.
With a lone cyclic letter the two signs instead give a tree edge, imposing only the integer-rank test on the other factor.
Free products preserve finite generation and torsion-freeness here by reduced words.
Thus any supplying group in (4) can be used as the other factor, choosing an infinite cyclic group at residue zero and treating trivial \(J\) numerically.
Conversely every fixed-marking residue belongs to \(\mathcal S_*\).

Block sums on free products give addition in \(\mathcal S_*\).
A rational kernel projection has rank congruent to the negative input rank, and the Schur border realizes that residue over the same group ring.
Hence \(D_J=R_J\) for all \(J\) implies both requested conditions.
Under (4) and the subgroup assumption every group-ring kernel projection is rational in its own group.
This supplies both the individual negative residues and the integer-rank test of C1985 (3), yielding \(D_J=R_J\).
C131 v1 identifies this equality with complete deletion.

### Source coverage

I found the indicated sources adequate for these uses.
The independent findings for [C2054](Yin_R_A2021_v1.md#finding), [C158 v2](Yin_R_A0172_v2.md#whole-finding) and [C1985](Yin_R_A1952_v1.md#finding) cover the inputs used here.
The corrected endpoint sign in C2054 agrees with the coefficient computation above.
The selected findings for C131 [v1](Yin_R_A0165_v1.md#group-algebra-criterion) and [v2](Yin_R_A0165_v2.md#division-closure-criterion) are self-reviews.
I checked the balancing and realization steps at their applications, using the recorded [regular closure and dominion results](../literature/JZ19/Yin_U001.md#epic-rank-linearization), [block formulas](../literature/MSY23/Yin_U003.md#msy23-u003) and [finite trace criterion](../literature/MSY23/Yin_U004.md#msy23-u004).
[Gurvits, Theorem 2.7](../literature/Gur04/Yin_U001.md#edmonds-rado-property) supplies attribution through C2054 for the paired row selection proved there.
I did not re-audit the underlying publications or reassess unrelated conclusions of the input Claims.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Initial decision](../../claims/Yin_C_A2060_v1.md#decision-initial) | Fixed C2060 v1 proposal and its declared inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2060_v1.md#statement) | All quantifiers, original positions and both witness variants, (2)–(4), individual tests and complete deletion. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2060_v1.md#argument) | Whole argument including the graphs, trace pairing, component construction (5)–(12), kernel (13), rank residues and universal implications. |
| [Finding](#finding) | [C2054 v1](../../claims/Yin_C_A2054_v1.md#decision-reviewed-fixed-marking) | Normalization and sign, enlarged right spaces, cut projections, row selection and polynomial detours. |
| [Finding](#finding) | [C158 v2](../../claims/Yin_C_A0158_v2.md#decision-reviewed-exact-subgroup-supports) | Regular descent for a free factor and the two-row trace identity on full expected support. |
| [Finding](#finding) | [C131 v1](../../claims/Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Tensor balancing over the factor group ring and detection of the regular closure by the unrestricted equation. |
| [Finding](#finding) | [C131 v2](../../claims/Yin_C_A0131_v2.md#decision-division-closure-criterion) | Evaluated affine realizations, simultaneous inputs by block sums and scalar Gram pivots. |
| [Finding](#finding) | [C1985 v1](../../claims/Yin_C_A1985_v1.md#decision-reviewed-free-factor-residues) | Intersection part 3, (3)–(4), subgroup ranks, rational Gram inversion and realization of negative residues. |

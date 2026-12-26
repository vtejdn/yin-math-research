---
author: Yin
---

# Excluding a positive congruence by subgroup intersections

## Finding

At 2026-12-26T09:10 UTC I independently reviewed for Yin the entire [C1930 v1 proposal](../../claims/Yin_C_A1930_v1.md#decision-initial) of 2026-12-26T09:06 UTC.
I worked in a separate agent context and had no part in developing the proof.
I formed my mathematical judgment from the fixed statement, argument, relevant Task contract and mathematical inputs before checking the selected decisions and review coverage of the supporting Claims.
I received no development discussion, author defense or earlier verdict on this proposal.

**Mathematical conclusion.**
The argument proves all the stated exclusions for (1), including the smaller ambient subgroup in the finite action case.
The proof also establishes the separate tail estimates and the finite expansion under normality alone.
These are restrictions on a possible construction for [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract).
They leave the torsion-free determinant question open.

### The logarithm and the two lists

In the finite tracial algebra injectivity gives an affiliated inverse, so \(X=\alpha(u)^{-1}u\) is a unit with \(\alpha(X)=X^{-1}\).
If its positive logarithm is integrable, the same holds for the inverse.
The reciprocal singular law then gives \(\tau\log|X|=0\).
The three translates have logarithmic determinant zero, hence so does their product by HS07.
On the other hand (1) gives a unitary \(W=\beta(P)^{-1/2}XP^{1/2}/2\).
In the order \(\beta^2(X)\beta(X)X\) the middle square roots cancel, leaving \(8\beta^2(W)\beta(W)W\) conjugated by \(P^{1/2}\).
Both endpoints of this similarity belong to the logarithmic ring, so C1504 at shift zero gives \(3\log 2\) for the same product.
This comparison requires no logarithmic bound on the conjugator or division of possibly zero determinants.

For a pair of positions, the left coset is \((g_i g_{i'}^{-1})L_{i'}\), whereas the right coset is \(L_i(g_i g_{i'}^{-1})\).
The first form places each term in the precise affiliated space of C1928.
Moving the terms outside the selected class or pair to the other side gives two nonempty lists, since \(b\ne0\).
Their common set is finite by the respective test, counting every other indexed pair even if two cosets coincide.
C1928 (2) applies to exact membership, including an empty common set.
For one pair the recovered coefficient in \(\mathbb C H\) translates back into \(U_L\cap\mathbb C H=\mathbb C L\), giving \(R\in F_L\) by inversion on both sides.
For the partition, the right coset form supplies a finite cover by right \(N_c\)-cosets using only the indicated one-sided index.
Intersections across classes or with the second list are empty or translates of finite groups.
This verifies (A), including the commensurable and malnormal specializations.
With one normal subgroup the cross intersections are conjugates of \(D\), and \(\beta\) transports the division and logarithm properties between \(J\) and \(K\).

I checked the alternative estimate without using C1928.
The normalized columns have Gram identity and the distinct left cosets give (2) after right compression.
In the finite-index matrix representation the support of the first diagonal block has trace at most the summed trace of the projection, namely the index times its subgroup trace.
Faithfulness gives domination on returning to that subgroup.
Thus \(\tau(G)\le d f(t)\), and \(2G+(G-E)^2-E=G^2\).
Only distinct classes occur in \(\tau(G^2-G)\), where the common Fourier labels give the bound in (3).
For (4) the diagonal terms bounding \(ZqZ^*\) have total trace \(k(w)\) before the factor \(n\), and the quadratic error costs at most \(n\tau((G-E)^2)\).
The complementary compression of \(Zq\) has squared norm at most \(mt/w\) and right support at most \(q\).
Consequently at \(w=2mt\) the two linear contributions cost at most \(3k(w)/4\) for large \(t\), giving (5).
Reversing the compression with the range of \(Zq_t\) costs \(mk(t)+f(2nt)/2\).
Combining gives \(f(4mnt)\le 8mnl d^2 f(t)^2\).
Once the linear factor is at most \((4mn)^{-3}\), monotonicity between successive scales yields cubic decay for both tails.
This suffices for the two square integrals and hence the stated Fourier support comparison.

For a single class put \(g=g_{i_c}\).
The index in the conjugate of \(L\) gives the finite right coset expansion of \(g^{-1}a^{(c)}R\) by taking adjoints in C581 (12).
The matrix of right multiplication by \(a^*\) is injective on rows over \(F_L\) because \(a^*\) is a unit and distinct right cosets are independent over \(U_L\).
Its right inverse recovers all entries from the group-ring row of \(g^{-1}Y_c\).
With a common left cutoff for those unknowns and a right cutoff for \(R\), expectation onto \(\mathcal N(L)\) retains precisely the identity coset on one side and \(a_{i_c}R\) on the other, between the same two cutoffs.
Cancellation therefore gives \(R\in F_L\).
In either order \(P,P^{-1}\) then have integrable positive logarithm, which suffices by the unitary factorization of \(X\).

### Normal subgroups and invariant coefficients

The bounded left and right cutoffs preserve each \(JgK\) Fourier subspace, so separation precedes their cancellation.
After translation to \(JK\), the matrix \(C\) obtained from (6) is the Gram matrix of \(k_i r\) for the expectation onto \(\mathcal N(D)\).
By faithfulness, a bounded row \(z\) in its left kernel satisfies \(\sum_i z_i k_i r=0\).
Canceling \(r\) gives zero coefficients on the distinct right \(D\)-cosets.
The kernel projection thus vanishes, and multiplying by the affiliated inverse expresses each \(A_i\) in \(\sum_j y_j U_D\).
The equality \(Jk_i\cap y_j K=y_j D k_i\) gives a finite list independent of the solution.

Finite conjugation image makes the center of \(D\) finite index.
The central coset determinant in C412 kills commutators and raises central elements to the index power, so torsion-freeness makes \(D\) abelian.
The same reasoning on finitely generated subgroups applies to the finite-conjugacy subgroup \(B\) of \(J_0\).
The finite action is faithful on \(F\) by its definition on \(D\).
Distinct orbit values make the Vandermonde determinant a unit of \(F\), hence of \(U_D\).
Uniqueness after permuting the equations gives invariant coefficients and independence over \(C\), also for the trivial action.

For (7), in a shortest relation over \(F_{J_0}\) among \(F\)-independent elements of \(U_D\), normalization and commutation with \(J_0\) remove the first coefficient.
Minimality forces all coefficients to commute with \(J_0\), since \(D\) is central there.
Their bounded transforms are supported on \(B\).
C158 v3 (1) applies to the locally indicable group \(J_0\) with subgroup \(B\), placing the coefficients in \(F_B\).
Clearing a common denominator over the abelian group \(B\) and separating its \(D\)-cosets contradicts independence over \(F\).
The finite sum over \(J/J_0\) is a ring by normality and a division ring by injectivity of left multiplication on a finite right vector space.
Separating those cosets proves (7) for \(J\), and the argument applies to \(K\) as well.

The right inverses used earlier act on the two coefficient rows over \(F_J,F_K\) with the same central multipliers \(f_\nu\).
Separating cosets and then using (7) proves both equations for each \(Y_\nu\).
Taking \(f_1=1\) forces all other terms to vanish for a rational pair.
The injective common-value map then has image in a fixed finite sum of copies of \(F\), which is finite dimensional over \(F_0\).
Thus every affiliated solution is a \(C\)-linear combination of pairs in this finite-dimensional rational space even without a hypothesis on \(J/D\).

### Producing a positive pair

The rational solution space is closed under adjoints.
A nonzero selfadjoint pair \((r,s)\) has two invertible components, and \(ZrZ^*=s\) identifies the space with \(A\) by right division by \(r\) on the first component.
In particular \(\theta(r x^*r^{-1})=s\theta(x)^*s^{-1}\).
This identity places \(c_0\) in \(A_C\).
The basis includes the identity, so \(P_0\ge P\) gives a positive unit.
Centrality of \(F_0\) permits \(a_i V=V M_i\), and the sum of squared entries bounds \(M_iM_i^*\) by \(L I\).
Therefore \(\iota(a_i)\iota(a_i)^*\le L\), making \(b_i=\iota(a_i)/L\) contractions.

The algebra \(C\) may have zero divisors.
For an ambient unit in either finite free algebra, a nonzero kernel projection of its multiplication matrix would supply a nonzero kernel column over \(C\).
This gives inverse closure by finiteness of the underlying matrix von Neumann algebra.
In particular \(c_0^{-1}=rP_0^{-1}\) gives the claimed \(T\), and \(T(1+T^2)^{-1}\) lies in \(\mathcal B\).
Faithfulness of the invariant expectation gives the same kernel argument for the Gram matrix \(G\).
Truncating finitely many central coefficients justifies its coordinate formula.
For a bounded \(L^2\)-limit the expected columns converge in \(L^2\), multiplication by \(G^{-1}\) preserves convergence in measure, and uniqueness of that limit gives membership in \(\mathcal B\).
The scalar iteration preserves sign and increases the absolute values to one off zero.
Bounded convergence and the zero kernel of \(T\) give \(\iota(x)=\operatorname{sgn}(T)\) with \(x^2=1\).

For (8), applying the expectation to the Gram inequality for the columns \(y b_j\) gives \(N_y^*G N_y\le\|y\|^2 G\) after central truncation.
Similarity by \(G^{1/2}\) thus gives the ordinary trace bound over the abelian coefficient algebra.
The trace pairing on \(A\) is nondegenerate since a nonzero element pairs with its inverse to give \(N\) in characteristic zero.
Its matrix in the rescaled basis stays over \(F_0\).
Applying (8) to \(b_i\iota(x)\) bounds each entry of \(B_0z\) by \(N\), so the inverse matrix over \(F_0\) and C513 put the coefficients in the logarithmic ring.
This step avoids any logarithmic assumption on \(G^{-1}\) or \(P_0\).

Now \(x r=P_0^{1/2}\operatorname{sgn}(T)T P_0^{1/2}\) is positive and \(\theta(x)s=Z(xr)Z^*\) is positive.
Both and their inverses have integrable positive logarithm by the involution identities and rationality of \(r,s\).
The polar factorization of \(Z\) between this pair gives the required integrability of \(X=2Z\).
Only the original pair must obey the \(\beta\)-relation.
Left translation of \(a,b\) by the same \(t\) preserves \(Z\) and conjugates the output, so the recovery works inside \(H_*\) and the periodic calculation still takes place in \(\Gamma\).

### Source coverage

I found the direct sources adequate for their stated uses.
I checked the selected decisions and their independent coverage in R1892, R1894, R275, R456, R1463, R526, R715, R354, R1228 and R172 v3 in the dependency order below.
I used these results within their recorded scopes and checked their applications here, without repeating all earlier proofs.
I also checked the separate support references against their statements and the coverage in R1887 and R1891.
For the external logarithmic ring I checked the HS07 author edition, pp. 3–7, against the source unit, including the fraction arguments and the two printing slips identified there.
I accept Definition 2.1, Lemma 2.3 and Propositions 2.5–2.6 for this finite algebra with faithful normal tracial state.
I did not re-audit the underlying bounded multiplicativity theorem.
The logarithmic determinant comparisons involve only units, so the convention at a kernel in the Task has no effect here.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1930 v1 proposal](../../claims/Yin_C_A1930_v1.md#decision-initial) | Fixed proposal dated 2026-12-26T09:06 UTC and the roles of the selected inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1930_v1.md#statement) | All hypotheses and exclusions for the two lists, one class, one pair and the normal case with finite conjugation image. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1930_v1.md#argument) | Whole argument through (1)–(8), both finite support proofs, right multiplication, finite descent, the sign, the determinant and the restriction to the smaller group. |
| [Finding](#finding) | [C1926](../../claims/Yin_C_A1926_v1.md#decision-reviewed-conditional-product) | The three cyclic factors divided by two give the positive equation by (5)–(6) when the periodic identities hold. |
| [Finding](#finding) | [C1928](../../claims/Yin_C_A1928_v1.md#decision-reviewed-finite-common-support) | Equation (2) for exact two-list membership with a finite or empty common set. |
| [Finding](#finding) | [C373 v3](../../claims/Yin_C_A0373_v3.md#decision-reviewed-subgroup-division-criterion) | Trace and unit preservation, common cutoffs on the proper side and both coset independence statements. |
| [Finding](#finding) | [C513](../../claims/Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Locally indicable case over the complex numbers, including every nonzero rational element and its inverse. |
| [Finding](#finding) | [C1504](../../claims/Yin_C_A1504_v1.md#decision-reviewed-affiliated-similarity) | Zero shift for logarithmic endpoints with an arbitrary affiliated conjugator, and multiplication in measure. |
| [Finding](#finding) | [C581](../../claims/Yin_C_A0581_v1.md#decision-reviewed-coset-sums) | Column and join estimates adapted here and the finite-index representation and expansion (12). |
| [Finding](#finding) | [C763](../../claims/Yin_C_A0763_v1.md#decision-reviewed-coset-elimination) | Right coset matrix (4) with the affiliated row recovery checked directly. |
| [Finding](#finding) | [C412](../../claims/Yin_C_A0412_v1.md#decision-reviewed-comparison-of-block-ranks) | The finite-index center calculation for torsion-free groups of finite conjugacy elements. |
| [Finding](#finding) | [C1277](../../claims/Yin_C_A1277_v1.md#decision-reviewed-central-values) | Permuting the finite action equations, with existence and uniqueness checked by the Vandermonde matrix here. |
| [Finding](#finding) | [C158 v3](../../claims/Yin_C_A0158_v3.md#decision-reviewed-locally-indicable-quotients) | Bounded transform and (1) for the finite-conjugacy subgroup of the locally indicable kernel of the action. |
| [Finding](#finding) | [HS07](../literature/HS07/Yin_U001.md#affiliated-logarithms) | Reciprocal singular law, logarithmic ring and determinant multiplicativity at the stated finite trace. |
| [Finding](#finding) | [C1922](../../claims/Yin_C_A1922_v1.md#a-finite-sufficient-condition-over-a-torsion-free-group) | Origin of the periodic ratio for an injective numerator. The exclusions need no factorization of the three-row matrix. |
| [Finding](#finding) | [C1925 v2](../../claims/Yin_C_A1925_v2.md#statement) | Comparison only with the distinct six-position rank test (4), which assumes no positive equation. |

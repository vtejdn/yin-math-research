---
author: Yin
---

# Independent review of absolute continuity and annihilators of Borel spectral projections

## Whole-proof finding

At 2026-12-12T20:56 UTC I independently reviewed for Yin the [working-tree candidate of 20:44 UTC](../../claims/Yin_C_A0394_v5.md#decision-borel-bands), including the full statement, argument, direct inputs and source scope.
I worked in a separate Codex context outside the development and repair of the proof.
I received the fixed claim and the review assignment without drafts, development discussion, author defenses or prior verdicts on this claim.
I reconstructed the argument and reported my initial findings before consulting the earlier reviews of its dependencies.
I find the proof complete for the stated operators and all Borel sets.

### The two compressions and the equality case

Scaling by \((\sum_i\|c_i\|^2)^{-1/2}>0\) carries centers, radii and Borel sets through the same dilation.
It preserves the active summands and the two injectivity conditions on ordered differences.
For each isotropic \(L\) the pairing against the vertical vectors gives \(V\perp Z_0\).
The vertical variables independently fill the two copies of \(Z_0\), so the output splits off their sum even before taking closure.
The remaining map is \(D-C\) on \(Q\), with rank \(2r-\operatorname{tr}q_+\).
Strictness in (3) is therefore equivalent to \(\operatorname{tr}q_+<r+d\).

I checked (4) with the original \(A\) in the [two-kernel argument](../../claims/Yin_C_A0394_v3.md#a-rank-bound-with-arbitrary-constant-diagonal-terms).
The diagonal sign exchanges the kernels.
Their intersection is the kernel on \(Q_0\) of \((I-Z)B_0Q_0\), and their join is orthogonal to the range of \(QB_0S\).
The identity coefficient of \(B_0^2\) is \(I\).
The squared norm losses from \(QB_0\) and \(B_0Q_0\) are thus bounded by \(\operatorname{tr}(I-S)\) and \(2d\), giving the two bounds in (4).
For each nonzero off-diagonal compression \(Y\) the ordered differences give the strict estimate
\[
  \operatorname{tr}((Y^*Y)^2)
  \le 2\|Y\|_2^2-\sum_i\operatorname{Tr}((d_i d_i^*)^2)
  <2\|Y\|_2^2
\]
by the [fourth moment calculation](../../claims/Yin_C_A0394_v3.md#ranks-of-the-two-off-diagonal-blocks).
The two types of differences apply separately to the two blocks, whose domains and ranges are respectively orthogonal.
Cauchy–Schwarz against the initial support yields the strict rank bound whenever at least one block is nonzero.
No separation of labels from their inverses across the two blocks is needed.

Write \(\delta=\operatorname{tr}Q_0-2d\).
If \(\delta>0\), the two ranks subtracted in (4) sum to more than \(\delta\).
If \(\delta<0\), their nonnegativity suffices, covering in particular a nonzero purely vertical space.
Equality can thus occur only with \(\delta=0\) and both compressions zero.
Then \(D\) kills \(Q_0\), and comparison of coefficients places \(c_i^*N_1,c_i N_2\) inside \(Z_0\).
Each kernel has dimension at most \(d\) by invertibility, so their sum of dimensions \(2d\) forces both images to be \(Z_0\).
The adjoint equation \(SB_0Q=0\) gives the two inclusions for the images of \(V\).
The containing spaces each have dimension \(d+(r-d)=r\).
Equality of spaces and preservation of orthogonality by the scaled unitaries identify the images of the two kernel complements exactly as stated.

On \(Q-Q_0\) the map \(C\) is a constant isomorphism onto its range and \(D\) maps into that range.
Thus the two kernels split off \(Q_0\), leaving the eigenspaces of the bounded \(Z_1=C^{-1}D\) there.
At equality their joint span is dense in this complement since the full join has trace \(2(r+d)-2d=2r\) inside \(Q\).
Consequently \(Z_1^2=I\).
If \(r>d\), choose any \(i\ne j\).
The upper diagonal block of \(Z_1^2\) would have coefficient \(U_iV_j\ne0\) at the nonidentity \(a_i a_j^{-1}\), with no other contribution there.
This also excludes \(d=0<r\).
If \(r=d\), both blocks of \(C\) vanish, so \(C_0=0\) and \(\lambda V\subseteq Z_0\).
Orthogonality and \(\lambda\ne0\) force \(L=0\).
This exhausts equality for every allowed \(H\), including when one label is the identity.

### The lower bound and the interval estimate

For an isometry \(J_L\) onto \(L\), the inputs to [C397 v1](../../claims/Yin_C_A0397_v1.md#statement) are \(k=1\), \(m=2N\), \(n=\dim L\) and \(Y_0J_L,Y_1J_L\) over \(\mathcal N(H)\).
Every nonzero subspace of the input maps to a nonzero isotropic subspace.
The two column copies have exactly the rank in (3), and \(J_L\) intertwines the free translations at the respective multiplicities.
This verifies the strict hypothesis on every required subspace.
The [candidate decision](../../claims/Yin_C_A0397_v1.md#decision-strict-free-rank) and its [reviewed decision](../../claims/Yin_C_A0397_v1.md#decision-reviewed-strict-free-rank) select the same statement and argument.
I checked the weight and word estimates and relied on [R339 v1](Yin_R_A0339_v1.md#strict-free-rank) for their unchanged independent coverage.
In particular the bound there uses \(b'<1\) and a strictly positive constant weight for these fixed inputs.
It gives (6) without any uniformity as \(L,\lambda\) vary.

The [terminal projection calculation](../../claims/Yin_C_A0394_v2.md#the-projection-onto-words-ending-in-the-free-generator) gives \(XJJ^*-JJ^*X^*=U_0^*S_0U_0\).
For \(A_e=U_0e\), polar decomposition identifies the norm of \(A_e^*S_0 A_e\) with that of \((A_eA_e^*)^{1/2}S_0(A_eA_e^*)^{1/2}\), since the latter is supported on the final space.
Both terms in the compressed commutator with \(T-a\) have norm at most \(\epsilon\).
The ordinary diagonal traces of \(A_eA_e^*\) are \(\mu_e\) and \(\operatorname{tr}(X^*eX)\le\|X\|^2\mu_e\).

Failure of (1) gives positive masses with \(\epsilon/\mu_e\rightarrow0\), hence \(\epsilon\rightarrow0\) even though (1) allows all positive radii.
The bounded positive matrices \(G_e\) admit a limit \(G\) along a subsequence on which also \(a\rightarrow\lambda\in K\).
Its trace is at least one, and (7) gives \(G^{1/2}S_0G^{1/2}=0\), making its range isotropic.
The identity coefficient of \(L_0eL_0^*\) then gives
\[
  \frac{\|D_LL_0e\|_2^2}{\mu_e}\longrightarrow\operatorname{Tr}_{2N}G\ge1,
  \qquad
  \frac{\|(I-D_L)L_0e\|_2^2}{\mu_e}\longrightarrow0 .
\]
The two outputs of the fixed pencil on \(L_0e\) are \((T-\lambda)e\) and zero because \(uX^*=A^*\).
The first satisfies \(\|(T-\lambda)e\|_2^2\le(\epsilon+|a-\lambda|)^2\mu_e\).
Boundedness controls the discarded component, contradicting (6) applied to the identity-fiber columns of \(D_LL_0e\).
Thus the bound is uniform on each compact set away from zero.

On bounded open intervals with closure away from zero, the component intervals of any open subset give trace at most \(C_K/2\) times its length when \(K\) is that closure.
Outer approximation and a countable cover yield local boundedness of the density off zero.
The [zero-shift case of v3](../../claims/Yin_C_A0394_v3.md#excluding-all-atoms) excludes the remaining possible singular mass.
Faithfulness gives zero spectral projection for every Lebesgue null set, hence absolute continuity of every vector measure.

### Full resolvents on an arbitrary measurable set

The block inclusion intertwines the terminal projections and the spectral calculus, so on each active block \(bp=0\) and the finite complex rank condition persist.
The restricted trace on \(B\) has strictly positive mass by faithfulness.
For the smaller projection \(e\) in the proof, \(Q_b bPe=Q_b Pbe=0\).
The identity \((s-T)P=P(s-T)+[P,T]\) gives the claimed minus sign after applying \(Q_b bR(s)\).
The adjoint of the selected right side sends the \(j\)-th basis vector to \(-e(\bar s-T)P R(\bar s)\xi_j\), of norm at most \(\sqrt2\epsilon\|R(\bar s)\xi_j\|\).
The first entry of the evaluation column already has squared Hilbert–Schmidt norm \(\operatorname{Tr}_r(J^*eJ)=\operatorname{tr}e\).

For each fixed selection of rows, polarization with a linear first variable expresses all entries as finite linear combinations of diagonal resolvent coefficients.
For each such coefficient \(m\), \(\operatorname{Im}m\le0\) gives \(|1+im|^2=1-2\operatorname{Im}m+|m|^2\ge1+|m|^2\).
The product multiplier is therefore zero-free, bounded by one and controls the entire selected matrix.
If its product with \(M\) has norm at most \(K_0\) and smallest singular value \(\sigma\), then
\[
 |f|^2\le K_0^{4r-2}\sigma^2,\qquad
 \sigma^2\operatorname{tr}e\le 2\epsilon^2\sum_j\|R(\bar s)\xi_j\|^2 .
\]
This gives (9) also for empty windows and singular matrices, with a constant allowed to depend on the selection.

The densities \(g,g_j\) are in \(L^1\), and \(p\xi_j=0\) forces \(\int_B g_j=0\).
The interval kernels have mass one and the resolvent kernels have mass \(\pi\).
After normalization, the \(L^1\) errors are bounded by the averages of translation differences as stated.
These differences tend to zero at zero and are bounded by twice the respective \(L^1\) norms, so the vanishing tails suffice.
Boundedness of \(f\) permits replacement of the interval average by \(g\) in the integral of (9) over \(B\).
The right side tends to zero there.

For a nonzero \(f\) normalized to have modulus at most one, the disk map takes zero to \(s_0\) and its boundary except for one point to height \(\epsilon\).
On circles avoiding zeros, each factored zero \(\alpha\) inside radius \(\rho\) contributes \(\log(\rho/|\alpha|)\ge0\) to the mean of the logarithm minus its value at the center.
The zero-free remainder contributes zero by harmonicity.
Fatou's lemma for the negative logarithm along radii increasing to one thus gives the upper bound in the claim.
The change of variable \(t=x-(y-\epsilon)\cot(\theta/2)\) gives precisely the displayed probability density, bounded below on any fixed bounded interval when \(0<\epsilon<y/2\).
Some \(B\cap[-n,n]\cap\{g\ge1/n\}\) has positive measure by positive mass.
On it a subsequence of the moduli tends to zero almost everywhere, contradicting the uniform logarithmic bound by Fatou's lemma again.
This proves vanishing of the chosen determinant without any boundary limit assumption.
Each selection can use its own multiplier and subsequence, so no countability of \(\Gamma\) is needed.

### From the minors to the annihilator

The exterior of a disk of radius greater than \(\|T\|\) is connected and meets the upper half-plane.
There the original minors continue analytically.
At \(s=1/z\) the resolvent contributes a common \(z\), and rescaling the last \(r\) columns by \(1/z\) gives the germ matrix in the proof.
A largest nonzero minor of order less than \(2r\) supplies a nonzero cofactor vector after adding one column.
Every output row kills it by maximality, and the coordinate identities hold on the same small disk by holomorphic continuation.
The identically zero matrix allows any constant vector.
Dividing by a common power of \(z\) gives a nonzero joint value at zero while keeping the image under \(b\) in the commutator range.

I checked the [translation argument of v3](../../claims/Yin_C_A0394_v3.md#right-translations-force-all-holomorphic-pairs) from this point.
Right translation commutes with \(b,T,X\) and moves coefficient \(g\) to the identity.
Subtracting the terminal indicator of \(g^{-1}\) from \(P\) gives the new pair in v5, whose image lies in a fixed finite-dimensional space for each fixed \(g\).
For \(v_0\ne w_0\) the coefficient at \(a_i u\) gives \((c_i(v_0-w_0),0)\) after division by \(z\).
For a nonzero diagonal pair the coefficient at \(a_i a_j^{-1}\), \(i\ne j\), gives \((-c_i c_j^* w_0,0)\) after division by \(z^2\).
Indeed the nonidentity differences in \(H\) and \(u^{-1}Hu\) are disjoint and the lower orders vanish at these positions.
The first-component space with second component zero is invariant under the scaled unitaries, hence reducing and therefore full by irreducibility.
The differences \(u^{-1}a_i^{-1}a_j u\) now yield every diagonal pair by invertibility of \(c_i^*c_j\).
This gives a basis over holomorphic germs by the determinant at zero.

The constant second-component basis gives one finite-dimensional space for all Taylor coefficients of the images, so the maps \(bT^jJ\) satisfy a nontrivial scalar linear dependence.
Right translations extend this relation to \(bQ(T)=0\).
The kernel of \(Q(T)^*\) is supported on finitely many real roots and vanishes by absolute continuity, giving dense range and \(b=0\).
The argument includes a full active projection.
For all decompositions the inactive summands give \(p\le E_W\), and if \(p=0\) both sides of (2) hold for every row.

### Regular projections, source scope and limits

I reused [R336 v3](Yin_R_A0336_v3.md#whole-proof-finding) for the unchanged no-atom, germ and regular projection arguments.
The separated-set resolvent step there is replaced entirely by (8)–(9) and the logarithmic estimate.
For the no-atom assertion the [two-row identity](../../claims/Yin_C_A0007_v13.md#two-rows-on-the-support-of-their-common-kernel) uses the duplicated graph with constant support \(L\oplus L\).
The two ranks each reach at least \(\dim L\), leaving zero joint nullity.
After adjoining the complementary kernel, full support over the constant matrices gives the bounded inverse required by [BBL21, Theorems 3.2 and 3.5(vii)](../literature/BBL21/Yin_U001.md#general-base-algebra-and-the-a0001-strategy-interface).
I checked the [retained trace calculation](../literature/BBL21/Yin_U001.md#trace-calculation-in-the-preprint) at zero, including the distinction between the shift \(b_j\) and the weight \(\beta_j\).

The [relative inverse graph](../../claims/Yin_C_A0158_v2.md#coordinate-projections-of-finite-systems) and [JZ19 regular closure construction](../literature/JZ19/Yin_U001.md#regular-closure-definitions) give finite group-ring systems for regular projections, using only finitely many operations and matrix regularity.
For a bounded matrix \(Y\) with finite-rank terminal commutator and kernel projection \(k\), \(Y(I-k)Pk=-[P,Y]k\) has finite rank.
Injectivity on the kernel complement gives the same for \((I-k)Pk\), and taking adjoints gives the other block.
This applies first to the system and then to \((Dk)^*\), where \(D\) selects the retained coordinates and \(k\) projects onto the system kernel.
The closed Hilbert image and the exact affiliated right module therefore have the same regular range projection.

For \(b\) affiliated over \(R_\Gamma\), \(bp=0\) implies \(b^{[-1]}bp=0\).
Applying the bounded assertion to the rows of this initial projection gives \(bE_W=0\), and the reverse direction follows from \(p=E_Wp\).
For each regular projection \(q\) dominating \(\operatorname{lp}(Dp)\), the rows of \((I-q)D\) give \((I-q)DE_W=0\).
Conversely \(Dp=DE_Wp\) gives domination by the regular \(\operatorname{lp}(DE_W)\).
This proves minimality for all \(m,D\), membership by \(D=I_N\), and the coordinate image conclusion with unnormalized lower bound \(\dim W\), positive exactly when \(p\ne0\).
The Hilbert assertion concerns the closure of the coordinate image.

I found the substantive source coverage adequate.
I used the cited source inspections at their checked scopes without a new audit of the analytic subordination or affiliated-ring foundations.
The [Poisson approximation](../literature/Voi98/Yin_U002.md#proposition-35-scalar-hilbert-transform-realization) concerns an \(L^3\) argument and the [Jensen formula](../literature/Den09/Yin_U001.md#mahler-conventions-and-singularities) concerns polynomials.
They serve only as comparisons here.
The \(L^1\) convergence and logarithmic bound follow from the calculations above.
The result gives no bounded-density estimate at zero and assumes no geometric construction or torsion restriction.
It leaves open the [general integer-dimension question](../../tasks/Yin_T_A0001_v1.md#contract) and [deletion of the commutation condition](../../tasks/Yin_T_A0003_v3.md#contract).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Whole-proof finding](#whole-proof-finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Whole-proof finding](#whole-proof-finding) | [Statement](../../claims/Yin_C_A0394_v5.md#statement) | All stated groups and coefficient systems, interval estimate, absolute continuity, arbitrary Borel sets, both row classes, least regular dominators and finite systems. |
| [Whole-proof finding](#whole-proof-finding) | [Argument](../../claims/Yin_C_A0394_v5.md#argument) | Whole proof through (1)–(9), all equality and zero cases, limiting arguments, resolvent minors, holomorphic pairs and regular supports. |
| [Whole-proof finding](#whole-proof-finding) | [C394 v3](../../claims/Yin_C_A0394_v3.md#decision-reviewed-regular-band-annihilators) | Compressed ranks, absence of atoms, terminal commutator, cofactor and translation arguments after the new minor test, regular projections and finite systems. |
| [Whole-proof finding](#whole-proof-finding) | [C397 v1 candidate](../../claims/Yin_C_A0397_v1.md#decision-strict-free-rank) | Strict rank hypothesis on every nonzero subspace of the chosen isotropic space and bounded conclusion (3) for one free letter. |
| [Whole-proof finding](#whole-proof-finding) | [C397 v1 reviewed](../../claims/Yin_C_A0397_v1.md#decision-reviewed-strict-free-rank) | Same fixed statement and argument for the bounded lower estimate with the individual choice of weights. |

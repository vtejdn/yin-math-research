---
author: Yin
---

# Independent review of the tracial cut and the three-coordinate reduction in C1942

## Finding

At 2026-12-26T10:52 UTC I independently reviewed for Yin the entire [statement](../../claims/Yin_C_A1942_v1.md#statement) and [argument](../../claims/Yin_C_A1942_v1.md#argument) of [C1942 v1 as registered at 2026-12-26T10:49 UTC](../../claims/Yin_C_A1942_v1.md#decision-initial).
**The proof establishes (1)–(12), including the simultaneous cut and the equivalence of the two length questions.**
I worked in a separate agent context and took no part in developing the proof.
I received the fixed input and the review assignment, with no development discussion, author defense or prior verdict on C1942.
I formed my mathematical findings from the claim, its mathematical inputs and the Task contract before checking the selected decisions and review coverage of the direct dependencies.

### The estimate uniform in the second projection

The product supports \(\epsilon_s(1)\otimes\beta_s\iota_a(1)\) in (1) are orthogonal in the first factor for distinct \(s\), and in the second factor for distinct \(a\) at fixed \(s\).
They sum to the identity and each has trace \(1/(2m)\).
On each piece the two normal inclusions preserve the respective states after normalizing the corner, so their tensor inclusion does also.
This proves multiplicativity, normality and trace preservation, hence injectivity, without making either component map depend on the input projection.

On the orthogonal complement of words beginning in \(s\), the creation block for a centered selfadjoint letter \(b_s\) has squared norm \(\tau(b_s^2)\).
Indeed insertion of \(b_s^2-\tau(b_s^2)\) between the reversed and forward input words gives zero trace, including for the empty word.
The orthogonal ranges bound the norm of the sum of creations by \((\sum_s\|b_s\|_2^2)^{1/2}\).
The annihilations give the same estimate by adjoints, and the remaining blocks act within mutually orthogonal spaces, giving (5).
For (6) the empty word must be excluded.
Right multiplication can remove a final \(s\) only from an input of length at least two, leaving the initial letter outside \(s\), whereas left multiplication creates an initial \(s\).
This proves orthogonality also with coefficients in \(A\).
The successive approximations are valid because the finite word inputs are bounded when \(X_s\) varies in square norm and the fixed \(X_s\) acts boundedly on either side when the inputs vary.

The doubled partial trace has variance half that of \(a_0\) by freeness, so \(v=\chi-\|a-\mu\|_2^2\ge\chi/2\).
The order bounds give \(-1\le X_s\le1\) even though \(a\) need not commute with \(P_s\).
Taking the trace of the square gives \(v\), since \(\tau(P_s a)=\tau(a^2)\).
Consequently the centered partial traces in (8) have squared norms at most \(\chi,v\), respectively, and operator norms at most one.

The compression \(qP_s q\) is the identity on the meet, so its square dominates that projection.
Expanding the commutator gives (9), since \(a\) commutes with \(q\).
For \(D_s(u,w)=\langle X_s u,wX_s\rangle\), (6) yields
\[
 D_s(z,z)=D_s(z_s,z)+D_s(z,z_s)-D_s(z_s,z_s).
\]
The two mean squares for multiplication of \(z\) are both \(W\) by traciality.
Since \(\sum_s\|z_s\|_2^2=t\), Cauchy–Schwarz bounds the mean absolute value by \(2\sqrt{Wt/m}+t/m\le W/2+3t/m\).
Subtracting this from \(W\) and using (8) gives the stated loss \((v/2-\sqrt{v/m}-7/(2m))t\).
Testing the centered \(\bar b-\mu\) against both \(q\) and \(1-q\) costs at most \(2t\|\bar b-\mu\|\).
Thus the coefficient of the net loss is at least
\[
 \chi\left(\frac14-\frac5{32}-\frac{11}{2048}\right)
 =\frac{181}{2048}\chi>\frac{\chi}{16}
 \qquad(m\chi\ge1024).
\]
No estimate divides by \(t\), and both endpoints of \(\lambda\) give equality in (2).

### The expected support and the uniform cut

Centering over \(B\) leaves centered first entries on elementary sums.
Separate normality extends the vanishing alternating expectations to the two von Neumann algebras in (10).
Write \(e=\Phi(P)\wedge r_c\) and \(q=s(E_B(e))\).
Faithfulness gives \(e\le q\), so the rows \((1-\Phi(P))q,(1-r_c)q\) have joint kernel \(e+1-q\) of full expected support.
The full support argument of C7 v13 applies directly to the individual kernel projections in the two free algebras.
For clarity, the external atom theorem applies first when the expected meet is boundedly invertible, in which case both shifts vanish by bimodularity.
Joining both individual projections with the base spectral cut of the expected meet on \([0,u)\) makes the new expectation at least \(u/2\) for \(0<u<1\).
The old join then has trace defect at most the trace of this cut, which tends to zero by full support.
This justifies the dimension identity even for diffuse \(B\).
Inside \(q\) the first kernel is \(\Phi(P)\wedge q\), and the second row has rank \(c\tau(q)\) by the product trace.
Subtracting both ranks from \(\tau(q)\) gives (10), including \(q=0\).

If \(\mu\le c\), (2) forces \(\tau(e)=0\) whenever \(m\chi\ge1024\), including \(\mu=c\).
If still \(\mu\le c\) but \(m\chi<1024\) and \(mc(1-c)\ge4096\), then \(\mu(1-\mu)<c(1-c)/4\) gives \(\mu<c/4\) since \(1-\mu\ge1-c\).
Now \(mc\ge4096\) gives \(2\sqrt{\mu/m}\le c/64\) and \(1/m\le c/4096\).
Thus (8) makes \(\|\bar b\|<c\), again forcing zero by (10).
For \(\mu\ge c\) both parameter tests are invariant under \((\mu,c)\mapsto(1-\mu,1-c)\).
The complementary meet vanishes, and the original join has trace one, giving \(\mu-c\).
This includes the constant projections and uses no choice varying with \(P\).
Normality preserves the zero spectral projection of \(Z^*Z\), and the bottom row in (4) intersects its image with \(r_c\).

### From a separated column to three graph coordinates

The two positive summands before expansion in \(Z_{ij}\) give precisely the joint kernel of the two complementary projections.
Normalizing the common \(k\) coordinates divides its trace by \(k\).
Since \(n\ge2\), each \(b_{ii}+\eta\le k\), so \(c_i(1-c_i)\ge\eta/(4k)\).
The specified \(m\) suffices simultaneously, and the \(1+k^2\) terms each produce \(2m\) separated terms with just one additional row term.
The threshold \(c_i\) is constant along row \(i\), giving (11).

For \(y,w\in\mathcal N\), successive right actions by \(y^{\rm op},w^{\rm op}\) act on entries by \(1\otimes wy\), as required by opposite multiplication.
The matrix transpose with entries returned to \(\mathcal N\) reverses the matrix products, preserves adjoints and is isometric.
The distinct labels leave only \(l+1\) single entries and a \(2\)-by-\(l\) block.
The identity arrows equate the entries to \(z\), and the inclusion arrows determine column \(\nu\) of the last block as \(X_{i\nu}z\).
The remaining equation is exactly \(T_{ij}z=0\).
Reading \(z\) back inverts this bounded parametrization.

In the order construction of C1940, \(I-P-Q=3I\) at zero parameter, so elimination in \(F\) remains valid for sufficiently small common positive \(\epsilon\) in the finite list of matrix algebras.
After undoing the fixed similarity, the involution gives a one-plus-two splitting and the three distinct cube roots give three diagonal maps in the two \(F\) bases.
The first row equates these maps, the first two columns force two copies on the lower block, and the last column recovers exactly the old equations upon cancelling \(\epsilon\).
Conversely three copies of any old solution work.
At zero parameter \(F^*GF=3I\), and in the resulting orthonormal basis the conjugate involutions have positive eigenspaces on the mutually orthogonal lines through \((1,\omega^a,\omega^{2a})\), \(a=0,1,2\).
They commute and generate a finite group normalized by the cubic generator, giving the asserted norm limit by continuity.

All changes between kernels and their inverses are bounded right module maps given by matrices over the spatial product.
Their polar decompositions preserve summed dimensions, including the first-coordinate identification of the graph intersection.
Each individual graph has one full input copy in normalized coefficient trace.
The joint coefficient trace divides the preceding summed dimension by \((3h)(3q)\), giving (12) and off-diagonal gap at least \(\eta/(18khq)\) with zero diagonal.
This depends only on \(k,\eta\), and the converse uses the specialization to three coordinates.
The reduction gives no length bound and does not settle [A0003](../../tasks/Yin_T_A0003_v3.md#contract).

### Source scope

I used the recorded source inspections of [AP18](../literature/AP18/readme.md#expectation-as-orthogonal-projection), [GY19](../literature/GY19/readme.md#the-two-factors-and-the-common-algebra) and [BBL21](../literature/BBL21/Yin_U001.md#general-base-algebra-and-the-a0001-strategy-interface) for the stated tracial expectations, free products and invertible expected kernel theorem over a general base.
I accept these inputs at those hypotheses without re-auditing the external proofs.
For attribution I checked [Ricard and Xu, arXiv v2, pp. 2–3](../../literature/pdf/RX06--arxiv-v2.pdf#page=2) and [Fact 2.6, p. 7](../../literature/pdf/RX06--arxiv-v2.pdf#page=7).
Their length-one discussion and decomposition apply to centered letters with faithful tracial states.
The separate constants in (5) follow by estimating the three terms individually as above.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1942 v1 initial decision](../../claims/Yin_C_A1942_v1.md#decision-initial) | Fixed input selection for the review. |
| [Finding](#finding) | [C1942 v1 statement](../../claims/Yin_C_A1942_v1.md#statement) | Both thresholds, simultaneous quantifiers, separated column and application to tracial arrays. |
| [Finding](#finding) | [C1942 v1 argument](../../claims/Yin_C_A1942_v1.md#argument) | Whole argument (1)–(12), including support, exact cut, both encodings, norm limit, dimension factors and length equivalence. |
| [Finding](#finding) | [C1299 v1 decision](../../claims/Yin_C_A1299_v1.md#decision-reviewed-simultaneous-inclusions) | Tracial free products, normal tensor inclusions and expectations. |
| [Finding](#finding) | [C7 v13 decision](../../claims/Yin_C_A0007_v13.md#decision-vertex-graph-ranks) | Full expected support and the two-row rank calculation for (10). |
| [Finding](#finding) | [C1940 v1 decision](../../claims/Yin_C_A1940_v1.md#decision-reviewed-three-coordinates) | Two linear maps, order construction, fixed similarity and finite group limit. |
| [Finding](#finding) | [C997 v1 decision](../../claims/Yin_C_A0997_v1.md#decision-reviewed-quiver-pairing) | Transposed opposite action on rectangular arrays only. |
| [Finding](#finding) | [R1250 v1](Yin_R_A1250_v1.md#finding) | Coverage of the tracial inclusions and source hypotheses in C1299. |
| [Finding](#finding) | [R20 v13](Yin_R_A0020_v13.md#whole-finding) | Coverage of the external atom identities, support cuts and two rows in C7 v13. |
| [Finding](#finding) | [R1907 v1](Yin_R_A1907_v1.md#finding) | Coverage of the original finite block operations and norm limit in C1940. |
| [Finding](#finding) | [R955 v1](Yin_R_A0955_v1.md#finding) | Coverage of multiplication in the opposite coefficient algebra in C997. |
| [Finding](#finding) | [AP18](../literature/AP18/readme.md#expectation-as-orthogonal-projection) | Theorem 9.1.2 and Remark 9.1.3 for unital inclusions with faithful normal tracial states. |
| [Finding](#finding) | [GY19](../literature/GY19/readme.md#the-two-factors-and-the-common-algebra) | Appendix A of arXiv v1 for the free product construction and factor expectations. |
| [Finding](#finding) | [BBL21](../literature/BBL21/Yin_U001.md#general-base-algebra-and-the-a0001-strategy-interface) | Theorems 3.2 and 3.5(vii) in arXiv v2 for boundedly invertible expected kernel over the general base. |
| [Finding](#finding) | [C1692 v1](../../claims/Yin_C_A1692_v1.md#removing-all-scalar-traces) | Comparison with the free conjugation estimate and its attribution only. |
| [Finding](#finding) | [C1708 v1](../../claims/Yin_C_A1708_v1.md#operator-bounds-for-bounded-letters) | Creation, annihilation and diagonal blocks as precedent for the direct estimate (5). |
| [Finding](#finding) | [C541 v1](../../claims/Yin_C_A0541_v1.md#scope-of-the-comparison) | Motivation for the ordinary tensor comparison only. |
| [Finding](#finding) | [C1918 v1](../../claims/Yin_C_A1918_v1.md#statement) | Spatial array and summed common trace conventions only. |
| [Finding](#finding) | [A0003 v3](../../tasks/Yin_T_A0003_v3.md#contract) | Scope of the reduction relative to the original criterion. |

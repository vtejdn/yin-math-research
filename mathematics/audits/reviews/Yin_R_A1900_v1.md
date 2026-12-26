---
author: Yin
---

# Restriction of a positive congruence to a smaller normal intersection

## Finding

At 2026-12-26T09:43 UTC I completed an independent mathematical check for Yin of the [C1932 v2 proposal](../../claims/Yin_C_A1932_v2.md#decision-initial) dated 2026-12-26T09:40 UTC.
I find the whole statement and argument correct, including the conditions on intermediate subgroups and the counterexample for the finite presentation test.
I worked in a separate context and took part in neither development nor revision.
I formed my findings from the fixed text, the [A0006 contract](../../tasks/Yin_T_A0006_v2.md#contract) and the necessary mathematical inputs before checking the selected decisions and review coverage of the direct dependencies.
The example attributed in v2 to an earlier reviewer was checked from its formulas in v2.
I consulted no earlier review of this claim or development discussion.

### Coefficient recovery

Normality puts the two expressions in (1) on the right \(J\)-cosets of \(AA^{-1}\) and the left \(K\)-cosets of \(BB^{-1}\).
The latter are also right \(K\)-cosets.
The two-sided cutoff and Gram calculation in C1930 gives (3) on exactly the allowed list, with zero coefficients permitted.
No positivity is needed here.

For (L), \(w v_j^{-1}\) has length at most four, conjugation by \(s_I^{-1}\) adds at most two and conjugation by a support element adds at most two more.
Thus the indicated generators lie in the original groups.
For intermediate choices use \(V_I\) from (L) and the prescribed \(s_I,v_j\).
In particular \(s_I^{-1}V_I s_I\le L_I\), \(V_I\le M_I\), \(L_I\le M_I\) and \(gL_Ig^{-1}\le M_I\) hold simultaneously.

On the \(J\) side a left relation \(p\mathsf B=0\) gives \((\sum_i p_i g_i)a^*=0\).
Injectivity in the finite tracial algebra makes \(a^*\) an affiliated unit, and the distinct right \(J\)-cosets separate all the coefficients.
The entries of \(\mathsf B\) and the labels \(zv_j^{-1}\) lie in \(\mathbb C V\), so elimination gives a right inverse over \(F_V\).
Multiplying \(y\) by this inverse gives \(x_i\in U_{DV}\).
The conjugate by \(g_1^{-1}\) lies in \(U_{DL_J}\), and \(a_1\) is nonzero in \(\mathbb C L_J\).
This proves (4), with the same argument for \(K\).
In (5) each central multiplier passes unchanged through these operations.
The rational part first lies over \(D_0 V\), then over \(D_0 L_J\) after conjugation and left division, since \(D_0\) is normal.
The analogous conclusion holds for \(D_0 L_K\).

### Copying and restricting the pair

In \(Q\rtimes H\), changing \(d m\) to \(d' m'\) changes the \(D\)-part by an element of \(D\cap M_I\), hence preserves \(\bar d\).
The product has first coordinate
\(\bar d^{-1}{}^{dm}(\bar d'^{-1})={}^m(\bar d'^{-1})\bar d^{-1}\),
the inverse of the projected \(D\)-part in the correct order even for nonabelian \(Q\).
The second projection is a left inverse, and on \(D L_I\) the first coordinate is trivial precisely for \(d\in D_0\).
This proves (6).

For (8), \(gRg^{-1}\) is over \(DM_J\), and the trailing group factors on both sides are fixed by the copy.
Conjugation of the copied input by \(g\) agrees with copying its conjugate on every \(d\ell\), since \(g\ell g^{-1}\in M_J\).
Normality of the induced maps and bounded transforms extend this identity to affiliated inputs.
Multiplication by \(v_j\) occurs after copying, so the copy need not fix \(v_j\).
The restrictions to \(D\) coincide, giving the same output in (7).
Both inputs remain positive units by the trace-preserving embeddings.
In C1926 take \(N=\mathcal N(H)\) in \(\mathcal N(\widetilde H)\).
Fourier restriction on each copied subgroup has image in the algebra of its intersection with \(H\).
The intersection property, (6) and covariance under \(a,b\) therefore give (9) without taking expectations of unbounded inputs.

For (10), \(W=D_0 M_J\) satisfies \(D\cap W=D_0(D\cap M_J)=D_0\).
The restricted left side of (8) belongs to \(U_W\), and right translation by \(v_j^{-1}\) preserves distinctness of the \(D\)-cosets.
For a common left cutoff \(l\) of the \(f_z\) and a right cutoff \(r\) of \(y\), bimodularity extracts \(l f_z\) and \(l\) from the respective bounded products.
Canceling \(l\) gives the displayed system with entries and right sides over \(\mathcal N(D_0)\).
For a row \(p\) of the kernel projection its quadratic form is the expectation of \(vv^*\), where \(v=\sum_z p_z k_z r\).
Faithfulness, cancellation of \(r\) and coset independence give \(p=0\).
The square matrix thus has an affiliated inverse over \(D_0\), as required for every restricted pair.

### Finite action and logarithms

The kernel of the action of \(D_0\) on itself is its center of finite index.
The determinant argument in C412 kills commutators after raising to the square of that index, so torsion-freeness makes \(D_0\) abelian.
For each \(I=J,K,J',K'\) the kernel of \(I\to\Phi\) is locally indicable, has finite index and contains \(D_0\) centrally.
These are the hypotheses for the central subgroup argument and finite coset decomposition of C1930 (7).
The Vandermonde expansion uses the faithful image \(\Phi\) on \(D_0\), independently of the size of the image of \(I\).
The invariants \(C\) commute with \(U_H\) by the bounded transform.

With \(c_1=1\), separation first on the original normal subgroup cosets and then over \(F_0\) proves the equations for every rational component in (5).
For rational \(R\), injectivity over \(J'\) forces all later \(r_\nu\) to vanish, hence also the corresponding \(Y_\nu,s_\nu\).
The common value therefore bounds the rational solution dimension over \(F_0\) by \(|E|[F:F_0]\).
The positive pair (9) ensures a nonzero component, and adjoints give a nonzero selfadjoint pair \((r,s)\) of units.
The inverse to the stated parametrization is \((r',s')\mapsto r'r^{-1}\), since conjugating this quotient by \(Z\) gives \(s's^{-1}\).

In the sign argument of C1930 the involution \(x\mapsto r x^*r^{-1}\) transports to \(y\mapsto s y^*s^{-1}\) under that conjugation.
The finite free extension over \(C\) embeds by the same injectivity.
For the bounded basis \(b_i\) in the new metric, the faithful expectation onto \(\mathcal N(D_0)^\Phi\) gives an invertible affiliated Gram matrix by independence over \(C\).
Inverting that matrix recovers coordinates in measure from bounded \(L^2\)-limits, so the polynomial approximation to the sign stays in the extended algebra at the limit.
The trace pairing over \(F_0\) is nondegenerate since every nonzero element of the division algebra pairs with its inverse to give the dimension.
The Gram inequality in C1930 (8) bounds the traces of left multiplication by the products of \(b_i\) with the sign.
Inverting the trace pairing therefore expresses the sign coordinates by a matrix over \(F_0\) applied to bounded entries, so C513 and HS07 give the logarithmic bounds on both sides.
None of these steps uses normality of \(J',K'\).
For \(W_1=S_1^{-1/2} Z R_1^{1/2}\) one has \(W_1W_1^*=1\) and \(W_1\) is a unit.
The factorizations \(Z=S_1^{1/2} W_1 R_1^{-1/2}\) and \(Z^{-1}=R_1^{1/2}W_1^* S_1^{-1/2}\) give both asserted bounds.
For the periodic pair common left translation leaves \(Z\) unchanged.
The original \(X=2Z\) has \(\alpha(X)=X^{-1}\), so trace invariance and multiplicativity give \(\log\Delta(\beta^2(X)\beta(X)X)=0\), whereas similarity using the original \(P\) gives \(3\log 2\).
No periodic relation is imposed on the restricted or improved pair.

### Finite orbits and examples

Given a finite presentation of the image, adjoin the labels of the finitely many generators upstairs and eliminate the previous generators.
This leaves finitely many relators whose lifts normally generate \(M_I\cap D\) in \(M_I\).
Taking all \(H\)-conjugates of the two finite lists gives a finite invariant generating set under the finite-orbit hypothesis.
Its generated subgroup contains both kernels and has finite action since the permutations determine the automorphisms.
The abelian quotient case follows from finite generation of subgroups of finite rank free abelian groups.
For \(J=K=D\), the shorter test also works directly because all coefficient labels relative to a representative in \(V\) lie in \(D\cap VV^{-1}\).
The normalization then lands over the normal closure on both sides.

In the two shift examples \(\omega(p_{i+1},q_{j+1})\) is the shift of \(\omega(p_i,q_j)\), and simultaneous negation of the two inputs preserves the cross term.
The commutators of \(p_i,q_j\) produce all the indicated basis vectors.
The successive torsion-free quotients and kernel give torsion-freeness, and projections of nontrivial subgroups onto a nonzero cyclic coordinate give local indicability at the first nonzero stage.
In the amalgam the copies intersect in \(D\) by reduced words, and a cyclically reduced word of length at least two has powers of increasing length.
Thus there is no new torsion.
The cycle and the involution respect the common subgroup.
The norm bound is \(1+2+1+1+1=6<10\), and ratios of translated support labels recover all three generators.
Corresponding pairs have identical infinite cosets on the two sides.
At height zero the ratios lie in the embedded free abelian group on \(p,q\), and at heights \(1,-1\) cancellation of \(t\) or inversion gives injectivity modulo \(D\).
This verifies the shorter test despite the unbounded orbit periods or infinite orbits.
In the direct product example the cycle gives the stated \(J,K\), and the support generators in \(X_1\) force \(D_1\subseteq M_J\cap D\), precluding finite action.

Finally take \(E=\{e\}\) as the chosen representative list for \(a=pq,b=t\).
The short lists (L) are trivial, and \(D\cap\langle pq,t\rangle\) is an admissible intermediate \(M_J\) with trivial quotient image.
The commutator has cross terms \(\omega(p_0,q_n)-\omega(p_n,q_0)=d_{n,0}-d_{-n,[n]}\).
Its two different first indices prevent cancellation and give exact period \(n+1\).
Neither finitely many generators in \(D\) nor a finite action can account for all these elements.
This refutes the implication for unrestricted intermediate choices while leaving (2) sufficient and the full torsion-free contract open.

### Source coverage

I checked the seven selected claim decisions and the applicable scopes of [R1896](Yin_R_A1896_v1.md#finding), [R1892](Yin_R_A1892_v1.md#finding), [R275](Yin_R_A0275_v1.md#exact-one-sided-criterion-over-the-actual-subgroup-division-ring), [R456](Yin_R_A0456_v1.md#finding), [R354](Yin_R_A0354_v1.md#comparison-of-block-ranks), [R304 v3](Yin_R_A0304_v3.md#compatible-hnn-finding) and [R1068](Yin_R_A1068_v1.md#finding).
The cited source coverage suffices for the uses here, including the [DW13 normal forms](../../claims/Yin_C_A0377_v3.md#normal-form-source) and the finite tracial logarithmic ring in HS07, Propositions 2.5–2.6.
I relied on the recorded source inspections and accepted inputs at these scopes without a new audit of the original external proofs or the entire transitive chain.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1932 v2 proposal](../../claims/Yin_C_A1932_v2.md#decision-initial) | Fixed proposal dated 2026-12-26T09:40 UTC and its direct inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1932_v2.md#statement) | All hypotheses, nested subgroup choices, finite presentation test, integrability and periodic exclusions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1932_v2.md#argument) | Whole proof including (L), (1)–(10), shorter test, shift and product examples and the intermediate subgroup counterexample. |
| [Finding](#finding) | [C1930](../../claims/Yin_C_A1930_v1.md#decision-reviewed-positive-congruence) | Intersection, right multiplication, finite invariant expansion, sign construction, translation and periodic similarity contradiction. |
| [Finding](#finding) | [C1926](../../claims/Yin_C_A1926_v1.md#decision-reviewed-conditional-product) | Covariance, existence without moments and the intersection property of conditional normalization. |
| [Finding](#finding) | [C373 v3](../../claims/Yin_C_A0373_v3.md#decision-reviewed-subgroup-division-criterion) | Subgroup embeddings, affiliated inverses, two cutoff orders and separation of cosets. |
| [Finding](#finding) | [C513](../../claims/Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Division closures over complex locally indicable group rings and logarithms of nonzero elements and their inverses. |
| [Finding](#finding) | [C412](../../claims/Yin_C_A0412_v1.md#decision-reviewed-comparison-of-block-ranks) | Determinant over a center of finite index and torsion-freeness. |
| [Finding](#finding) | [C377 v3](../../claims/Yin_C_A0377_v3.md#decision-reviewed-compatible-hnn) | Reduced amalgam words and exact intersections of the copies. |
| [Finding](#finding) | [C1114](../../claims/Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Preservation of torsion-freeness under iterated amalgamation. |
| [Finding](#finding) | [HS07](../literature/HS07/Yin_U001.md#affiliated-logarithms) | Ring closure and determinant multiplicativity for the indicated finite tracial inputs. |

---
author: Yin
---

# Review of the complex Atiyah coverage for the congruence vertices

Date: 2026-12-02T05:01 (UTC).
This review was performed for Yin by a separately assigned agent that did not develop the local application or inherit its proof-development discussion.
The fixed ledger, selected source supplement, Task contract and necessary mathematical inputs were supplied directly.
The initial source-file read also exposed the older JZ19 source-audit account; its earlier findings were not used as a substitute for reading the original statements or checking this application.
No separate earlier review of this ledger application, exploratory draft or research-agent discussion was consulted.
The independent relationship below concerns the local source applicability and its consequences, not a new independent proof audit of JZ19, FL06 or LL18.

## Inputs and inspection depth

The primary reviewed artifact is the complete mathematical application in [L_A0001 v2](../../ledger/Yin_L_A0001_v2.md), as read on the review date, together with the exact [JZ19 congruence-group supplement](../literature/JZ19/Yin_U001.md#torsion-free-p-adic-analytic-pro-p-groups).
The [A0001 contract](../../tasks/Yin_T_A0001_v1.md#contract) fixes arbitrary finite rectangular complex group-ring matrices, left convolution and the unnormalized matrix trace.
The original [JZ19 journal PDF](../../literature/pdf/JZ19.pdf) was read directly on PDF pp. 1, 3--5 and 73, corresponding to printed pp. 464, 466--468 and 536; the two decisive pages 467--468 were also rendered and visually inspected.
This checks the publication identity, analytic rank convention, noncountable-group convention, subgroup passage, Corollary 1.2(4), Theorem 1.1 and the FL06 attribution.
The original [LL18 arXiv v3](../../literature/pdf/LL18--arxiv-v3.pdf) was read on PDF pp. 1, 9--10, and p. 10 was visually inspected, for the actual affiliated closures and Theorem 2.3(3).
These established external statements are accepted at the checked statement-and-applicability depth; their original proofs and the original FL06 proof were not re-audited.

The endpoint definitions, ordered calculation, exact kernel and quantitative estimate in [C170 v4](../../claims/Yin_C_A0170_v4.md#statement) were read and checked at the scope used below.
The actual unit assertion for the same scalar \(p\) in [C121 v1](../../claims/Yin_C_A0121_v1.md#statement) is retained as an established project input; this review does not redo that Claim's full supporting proof.
The punctured full-rank theorem of C170 is likewise retained at its fixed scope, rather than newly independently reviewed here.
The [C370 v4 conditional conclusion](../../claims/Yin_C_A0370_v4.md#consequence-for-the-research-route) and its actual localization chain were inspected to determine exactly which hypotheses this application supplies.
This is not another full review of C370's free-group calibration or its external ring-theoretic foundations.
The earlier synthesis was read only for its [division-closure interface](../../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface), known positive classes and [infinite-edge obligation](../../ledger/Yin_L_A0001_v1.md#infinite-edge-probe).

<a id="congruence-vertex-source-applicability"></a>
## Finding: the stated vertex coverage and its endpoint consequence are valid

No gap was found in the complete local application in L_A0001 v2.
It establishes \(SA_{\mathbb C}(V)\) and \(SA_{\mathbb C}(N)\) for \(V=\Gamma(3)\leq\mathrm{SL}_3(\mathbb Z)\) and \(N=\Gamma(6)\), with the Task's quantifiers and trace.
It does not establish \(SA_{\mathbb C}(V_1*_{\langle b\rangle}V_2)\).
The following checks give the scope and reasons for this finding.

### Exact source, coefficients and trace

JZ19 Corollary 1.2(4), printed p. 468, states the strong Atiyah conjecture over \(\mathbb C\) for torsion-free \(p\)-adic analytic pro-\(p\) groups.
There is no algebraic-coefficient restriction in this conclusion.
Conjecture 1 on p. 467 quantifies over all finite rectangular matrices and requires rank in \(\operatorname{lcm}(G)^{-1}\mathbb Z\).
Pages 466--467 define rank using right multiplication on the discrete regular Hilbert space, with the sum of the coordinate traces, and explicitly define noncountable-group rank through a finitely generated subgroup containing the matrix support.
Consequently the compact topology of the ambient group is used only to verify the group-theoretic hypotheses, not to replace the discrete trace by compact Haar measure.
The subgroup assertion on p. 468 applies here because all the relevant least common multiples equal one.
The selected U supplement accurately records these points and the limited depth of the FL06 reliance.

The representation conversion preserves both matrix sizes and the allowed coefficients.
For \(a=\sum_g c_g g\), write \(a^\iota=\sum_g c_g g^{-1}\).
The complex-linear unitary \(J\delta_h=\delta_{h^{-1}}\) satisfies \(J\lambda(g)J=R_{g^{-1}}\), where \(R_g\) means right multiplication by \(g\).
For a Task matrix \(A=(a_{ij})\in M_{m,n}(\mathbb CG)\), the corresponding source row matrix has entries \(B_{ji}=a_{ij}^\iota\).
Its operator is the componentwise \(J\)-conjugate of the original column operator, and \(J\) fixes every identity-coordinate vector used in the trace.
Thus its kernel dimension agrees with the Task's kernel dimension; source rank integrality gives kernel integrality by subtracting from the integer domain size \(n\).
This conversion does not require the coefficients to be real or algebraic.

### The containing group and the subgroup application

The chosen \(K=I+3M_3(\mathbb Z_3)\) is a group: its determinant is a unit, multiplication preserves the congruence condition, and the inverse of \(I+3A\) lies in the same congruence neighborhood.
It is a compact open subset of \(\mathrm{GL}_3(\mathbb Q_3)\); the nine entries give a chart in an open subset of \(\mathbb Q_3^9\), and inversion is analytic because the determinant does not vanish there.
For \(K_r=I+3^rM_3(\mathbb Z_3)\), conjugation preserves the entrywise ideal \(3^rM_3(\mathbb Z_3)\), so \(K_r\) is normal in \(K\).
The displayed quotient homomorphism in L is onto with kernel \(K_{r+1}\), since \(2r\geq r+1\) for \(r\geq1\).
It follows that \([K:K_r]=3^{9(r-1)}\); the separated complete entrywise filtration identifies \(K\) with the inverse limit of these finite three-groups.

The exact cubing formula in L is correct, including the boundary value \(r=1\).
Both correction coefficients \(3^r\) and \(3^{2r-1}\) in its bracket are divisible by three, so a nonzero residue of \(A\) survives and the minimum entry valuation increases by exactly one.
For an exponent prime to three, the linear binomial term has unchanged minimum valuation while all higher terms have larger valuation.
Decomposing a positive exponent as \(3^k l\) therefore proves that no nonidentity element of \(K\) has finite order.
This supplies every hypothesis of Corollary 1.2(4).

The entrywise map \(\mathbb Z\hookrightarrow\mathbb Z_3\) is injective and places \(V\), and then \(N\leq V\), inside \(K\).
For integer matrices the simultaneous level-three and level-two congruences are exactly the level-six congruence, so this \(N\) agrees with C170's subgroup.
No claim of a closed image or a discrete image in the three-adic topology enters the argument.
For a matrix with finite support in either vertex subgroup, the same finitely generated support subgroup computes its rank in \(K\) and in that vertex subgroup.
The resulting integrality covers every finite matrix size and every finite complex coefficient family.

LL18 Theorem 2.3(3) is stated for the actual division closure in \(U(G)\), and its hypothesis agrees with the newly obtained torsion-free integrality assertion.
Its algebraic von Neumann-module kernel has the same dimension as the Hilbert-space kernel: both are represented by the same kernel projection of the bounded matrix.
Thus the application to \(D_V\subset U(V)\) and \(D_N\subset U(N)\) is legitimate.
In particular every nonzero element of either group algebra has its inverse in that actual affiliated algebra.
An abstract embedding into a different division ring is not being used to infer analytic rank.

### The endpoint calculation

The vertex inclusion in the amalgam embeds \(N\), and left convolution by \(X\in M_n(\mathbb CN)\) preserves each right coset \(Nt\).
The map \(\delta_h\mapsto\delta_{ht}\) identifies each such summand with the regular \(N\)-operator; the kernel projection is the direct sum of these copies.
The canonical trace uses the summand \(N\), so \(\dim_G\ker X=\dim_N\ker X\), without an index factor.

For C170's original matrix at zero, the second block equation is \(p(y-x)=0\), hence \(x=y\) by the retained actual unit property of \(p\); the first equation then says \(Xy=0\).
The isometry \(v\mapsto(v,v)/\sqrt2\) identifies its kernel with \(\ker X\), and the displayed projection
\[
 \frac12\begin{pmatrix}P_X&P_X\\P_X&P_X\end{pmatrix}
\]
has unnormalized trace equal to that of \(P_X\).
Therefore
\[
 \operatorname{rk}_G M_X(0)=n+\operatorname{rk}_N X\in\{n,n+1,\ldots,2n\}.
\]
This conclusion covers the entire endpoint family, including zero and singular \(X\).
It quantizes the endpoint rank without computing which integer occurs.

The direct evaluation on \((v,v)/\sqrt2\), for \(Xv=0\), still gives norm exactly \(|z|\|v\|\), because the two translations are unitary.
The small-spectrum lower bound follows from the finite von Neumann dimension inequality: a spectral subspace of trace smaller than \(\dim_G\ker X\) would leave a nonzero intersection of its orthogonal complement with that diagonal kernel subspace, where every nonzero vector would have its norm increased by a factor strictly larger than \(|z|\).
Thus the projection identity and the quantitative estimate remain correct after the new source application.
Together with the retained punctured full-rank result, \(X=\operatorname{diag}(0,1)\) still gives ranks four away from zero and three at zero.
The failure of endpoint rank preservation remains a valid obstruction, while the integer-valued nature of the endpoint rank is already known.

### The unresolved double and localization boundary

The same map \(V\hookrightarrow K\) on both vertices induces a homomorphism from the double, but not an embedding.
Indeed \(a=I+9E_{13}\) is not a power of \(b=I+3E_{12}\); the amalgam normal form makes \(a_1a_2^{-1}\) nonidentity, whereas the induced map kills it.
Accordingly Corollary 1.2(4) cannot be applied to the double through this particular map.
This says nothing about the existence of some other faithful realization, and L correctly supplies none.

The newly established vertex division property is only one part of C370's conditional hypotheses.
LL18 p. 9 distinguishes the canonical epimorphism from the abstract universal matrix localization to the actual rational closure from an isomorphism; Theorem 2.3(3) alone supplies no injectivity assertion for that epimorphism.
C370's identification of the coproduct with the vertex localization uses the vertex universal properties, while its global localization and the subsequent Tor transfer require the compatible actual global division/localization identification.
The present argument establishes none of those remaining assertions for the congruence double.
In particular it does not prove \(\operatorname{Tor}_1^{\mathcal R}(U(G),U(G))=0\), and it does not establish the Task's universal contract.
The finite-rank free calibration and its conditional extension are not contradicted or strengthened beyond supplying the vertex division input in this different group.

The conclusion that a construction leaving only a matrix over \(\mathbb CN\) cannot add new vertex integrality coverage is justified.
A proved rank-preserving reduction from an arbitrary original-group matrix to such a matrix would be an additional substantive input; this review does not supply or assume one.

## Scope of the source-completeness conclusion

The mathematical dependencies actually used for the coverage conclusion have their original statements and local interfaces checked above.
No new novelty search, independent audit of JZ19's entire coefficient-change proof, or FL06 proof audit is claimed.
The BLLS14 discussion and the account of the research agent's earlier searches are contextual and are not premises of this application; this review does not certify that historical search activity or separately re-audit BLLS14.
No correction to the fixed inputs is proposed by this finding.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Congruence vertex source applicability](#congruence-vertex-source-applicability) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Congruence vertex source applicability](#congruence-vertex-source-applicability) | [Complete application](../../ledger/Yin_L_A0001_v2.md#existing-complex-atiyah-coverage-for-the-congruence-vertices) | All local mathematical application arguments, source and trace interfaces, endpoint consequence and stated double/localization limitations; historical search activity excluded as stated above. |
| [Congruence vertex source applicability](#congruence-vertex-source-applicability) | [Exact source supplement](../literature/JZ19/Yin_U001.md#torsion-free-p-adic-analytic-pro-p-groups) | Corollary 1.2(4), arbitrary complex coefficients, discrete noncountable-group convention, subgroup passage and actual source-proof inspection boundary. |
| [Congruence vertex source applicability](#congruence-vertex-source-applicability) | [Task contract](../../tasks/Yin_T_A0001_v1.md#contract) | Quantifiers and unnormalized trace matched only for V and N; no universal Task completion. |
| [Congruence vertex source applicability](#congruence-vertex-source-applicability) | [Division-closure interface](../../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface) | LL18 Theorem 2.3(3) checked in the exact original v3 at statement-and-applicability depth. |
| [Congruence vertex source applicability](#congruence-vertex-source-applicability) | [C170 statement](../../claims/Yin_C_A0170_v4.md#statement) | Exact matrix family, endpoint rank and projection, retained punctured theorem and unchanged scope limits; no new whole-punctured-proof review. |
| [Congruence vertex source applicability](#congruence-vertex-source-applicability) | [C170 endpoint argument](../../claims/Yin_C_A0170_v4.md#the-original-kernel-is-retained-exactly-at-zero) | Kernel equations, projection, trace and subgroup equality checked, with p's unit property retained from C121. |
| [Congruence vertex source applicability](#congruence-vertex-source-applicability) | [C170 quantitative argument](../../claims/Yin_C_A0170_v4.md#quantitative-collapse-on-the-transported-kernel) | Exact diagonal-kernel norm and spectral lower bound checked; they do not imply endpoint rank preservation. |
| [Congruence vertex source applicability](#congruence-vertex-source-applicability) | [C121 unit input](../../claims/Yin_C_A0121_v1.md#statement) | Applicability of the same actual unit p only; the fixed theorem is reused, not fully re-audited. |
| [Congruence vertex source applicability](#congruence-vertex-source-applicability) | [C370 conditional boundary](../../claims/Yin_C_A0370_v4.md#consequence-for-the-research-route) | Vertex division is supplied; vertex universal localization and compatible actual global division/localization remain unsupported by this application. |
| [Congruence vertex source applicability](#congruence-vertex-source-applicability) | [Infinite-edge obligation](../../ledger/Yin_L_A0001_v1.md#infinite-edge-probe) | The exact first-Tor obligation remains unresolved; no dimension-vanishing substitution or unrestricted amalgam theorem is inferred. |

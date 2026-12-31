---
author: Yin
---

# Independent review of Fourier support and ranks on doubles with increasing edge groups

## Finding

At 2026-12-31T12:37 UTC an isolated agent who had no part in developing the proof reviewed the entire statement and argument of C2740 v1 for Yin.
The initial inputs were the claim, the indicated mathematical passages of its direct references and the A0006 v2 contract.
The reviewer saw no prior verdicts or proof development discussion.
The equivalences and the conditional estimates hold under the stated integer rank assumption for complex matrices on torsion-free groups.
Assertion 3 quantifies over all finitely generated marked vertex groups and all the specified increasing sequences, with eventual equality for each fixed matrix separately.

### Division rings and supporting subgroups

The scalar division step can also be checked using the block construction later in C2740.
For an expression \(f=wA^{-1}v\) with \(A\) of size \(d\), its rank is
\[
  \operatorname{rk}\begin{pmatrix}A&v\\w&0\end{pmatrix}-d
\]
by elimination in the affiliated algebra.
The construction needs only inverses already defined as affiliated units.
Thus integrality forces every nonzero scalar in either division closure to have rank one, with both supports full by finiteness of the trace.
Both division rings are closed under adjoints, so elimination and the Gram inverses of C2738 apply, with relative inverse zero for the zero matrix.

Right coset decomposition preserves and reflects invertibility, so the finitely many labels of an expression suffice even in a countable overgroup.
Amalgamating finitely many of the countable groups preserves countability and torsion-freeness, since a cyclically reduced word of syllable length at least two has nontrivial powers by normal form.
Realizing finitely many expressions in such an amalgam gives the C1943 intersection identity for either field.
The bounded graph entries \(p,q\) recover \(f=qp^{-1}\), so their combined Fourier supports generate the same minimal subgroup in every ambient group.
Consequently finite generation for bounded entries suffices, and a failure already occurs for a bounded entry.
For \(f\in E_H(k)\), finite generation in its expression subgroup puts \(S(f)\) inside a single \(H_i\), and the intersection identity then gives \(f\in E_{H_i}(k)\).
The reverse inclusion follows from the same identity.
Conversely, applying (1) to an exhaustion of the countable \(S(f)\) forces one term to contain all of \(S(f)\).

### The projection on the edge

Each splitting in C398 adds one to the rank independently of the edge, and the stack adds \(m\).
Its kernel has the nullity of the sum, so C7 v13 (1) gives (4) with \(n\) the full input width of the stack and the summed trace.
The two rows are bounded vertex matrices and expectation is onto the common edge algebra.

In the amalgam of \(n+1\) copies, the joins belong to the division closure by taking supports of sums of projections.
Their \(n+2\) nested values including zero have integer traces in \([0,n]\).
At equal consecutive traces the projections coincide.
Permuting the copies in the larger join shows that any one of them can be omitted, and the other copies were already absent.
The intersection in C2711 thus puts this join over \(H\), including when the first projection vanishes.
Every edge projection dominating \(P\) dominates all its copies, and trace against the complementary edge projection detects domination equally before and after expectation.
This identifies the join with \(Q\) and realizes its entries in \(E_H(k)\) without assuming expectation preserves the division closure.

Equation (1) puts the finitely many bounded entries together in one \(\mathcal N(H_i)\).
At later indices the dimension of the complementary domain plus the two vertex ranks on \(Q\) bounds the stacked rank from above by its limit value.
Normal form requires only finitely many edge membership tests per word, giving convergence of Gram moments on a common compact interval.
Upper semicontinuity of the mass at zero gives the opposite lower limit for ranks, and integrality gives eventual equality.

### The fixed square and the logarithmic estimates

The triangular inverse has upper right block \(A^{-1}vw'(A')^{-1}\), and the bordered inverse for inversion has last diagonal entry \(-f^{-1}\).
Scalar denominators in the rational case go into \(A\), so the construction preserves integral data and fixes the template before \(K\) is chosen.
In the double the Schur complement is \(-T_K\).
The two Fourier expansions coincide on \(K\) and have disjoint remaining supports, giving \(\|T_K\|_2^2=2\rho_K^2\).
This argument from C1127 works over either field.
For every proper \(K\le S(f)\) the complement is a unit, whereas at \(S(f)\) it vanishes and contributes exactly one to nullity.
If \(S(f)\) is infinitely generated, every finitely generated \(K\) in the assertion is proper.

For the affiliated column, put \(F_j=\mathbf1_{[0,j]}(|W|)\).
The bound \(\tau(e)-\tau(e\wedge F_j)\le \tau(I-F_j)\to0\) gives density in \(e\) without commutation.
The last coordinate gives right support \(e\) for \(We\) and \(\|x\|\le\|Wx\|\) on its restricted domain.
There \(\|Z_KWx\|=\|T_Kx\|\le u\|Wx\|\), which passes to the closed image since \(Z_K\) is bounded.
Its dimension is \(\tau(e)\) by polar decomposition, and it meets the spectral space strictly above \(u\) trivially.
Both kernels vanish for proper \(K\), giving the stated comparison with zero omitted.
Chebyshev gives the first inequality in (3).
Integration against \(du/u\) on \((0,1]\) and Jensen applied to the probability law of \(|T_K|^2\) give the second, with bound \(-\tfrac12\log(2\rho_K^2)\) also valid for infinite loss.
Along every indicated exhaustion the Fourier tails tend to zero while the size and coefficient sum of the fixed template bound the positive logarithms.
This proves conditional failure of template uniformity with the trace convention of A0006 v2 and leaves individual finiteness undecided.

### Scalar fields and source scope

The integral injective test rules out every rational failure by the preceding square, hence yields the full rational assertion 3 through assertions 1 and 2.
The inclusion \(D_G(\mathbb Q)\subseteq D_G(\mathbb C)\) gives assertion 1 over the rationals from its complex version.
The implication from rational to complex coefficients uses the global quantifier in 3.
Each \(L=J^a\times\mathbb Z^b\) is finitely generated and torsion-free, as are \(G\times L\) and the finite-stage edges \(H_i\times L\).
The common \(L\) commutes with both copies of \(G\), giving the product identification, and its marked generators can all be taken from the first vertex.
Thus the rational assertion supplies all integral tests with the separate markings required in C449 (1).
Complex nullity convergence on the original sequence then implies eventual rank equality by integrality.
This also ensures that a failure for either field admits the rational witness and the single integral square.

The cited project statements and constructions cover the direct uses checked here.
No missing direct source was identified.
The review takes the indicated project inputs at their stated scopes and does not re-audit their underlying literature or establish the integer rank hypothesis.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2740 statement](../../claims/Yin_C_A2740_v1.md#statement) | Both fields, all three assertions, restricted square tests and all consequences of failure. |
| [Finding](#finding) | [C2740 argument](../../claims/Yin_C_A2740_v1.md#argument) | Entire proof, including the finite joins, affiliated column estimate and change of field. |
| [Finding](#finding) | [C2738](../../claims/Yin_C_A2738_v1.md#factorization-at-the-limiting-marking) | Division closure and relative inverses under integrality. |
| [Finding](#finding) | [C1943](../../claims/Yin_C_A1943_v1.md#coefficients-in-larger-groups) | Simultaneous realizations and subgroup restriction. |
| [Finding](#finding) | [C377 v4](../../claims/Yin_C_A0377_v4.md#tail-preservation-of-every-finite-reduced-loop) | Normal form for amalgams and finite membership tests. |
| [Finding](#finding) | [C398](../../claims/Yin_C_A0398_v1.md#factoring-a-matrix-across-a-cut) | Word splitting, stacked matrix and rank formula (6). |
| [Finding](#finding) | [C7 v13](../../claims/Yin_C_A0007_v13.md#statement) | Formula (1) for the two bounded vertex rows with summed trace. |
| [Finding](#finding) | [C2711](../../claims/Yin_C_A2711_v1.md#recovering-the-support-in-k-copies) | Consecutive joins, subgroup intersection and least dominating projection. |
| [Finding](#finding) | [C1127](../../claims/Yin_C_A1127_v1.md#loss-on-the-double) | Fourier distance identity and logarithmic comparison at scalar rank one. |
| [Finding](#finding) | [C449](../../claims/Yin_C_A0449_v1.md#statement) | Product hypotheses and complex convergence in (1). |
| [Finding](#finding) | [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) | Trace, omitted zero and the scope of the conditional uniformity consequence. |

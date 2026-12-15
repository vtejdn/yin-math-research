---
author: Yin
---

# Independent review of the witnesses in every nontrivial image

## Finding

At 2026-12-15T15:47 UTC I found the full [statement](../../claims/Yin_C_A0648_v1.md#statement) of C648 v1 established by its [argument](../../claims/Yin_C_A0648_v1.md#argument) in Git blob `12c43b499fffffc72abaefe256bff2bc12b27692`.
I reviewed for Yin in a separate agent context with no part in development or repair.
I received the fixed candidate and the scope of review without proposer dialogue, author defenses or prior verdicts.
I checked the relevant Task conventions, necessary arguments and source passages and reported my first findings before comparing the independent findings [R406](Yin_R_A0406_v1.md#finding), [R595](Yin_R_A0595_v1.md#finding) and [R598](Yin_R_A0598_v1.md#finding).
For C464, C644 and C647 respectively, retaining the initial decision, restoring its selector and omitting the subsequent adoption reproduced the three candidate blob identifiers recorded there.
I use those findings only for the unchanged inputs specified below.

### The same integral matrices in every image

The vertex images have orders \(1,\ell,\ell^2\).
Pushing the line partition forward with multiplicities and using the line equations cancels every line contribution even if lines collapse or different lines have the same image.
The sum of the equations gives \(\ell+1=0\) in the field, so the factor \(\ell^2\) is one and \(\sum_v W_vP_v=I_m\).
This verifies the application of [C644, (1)–(5)](../../claims/Yin_C_A0644_v1.md#application-to-incidence-groups-and-their-quotients) with R595.

I checked [the lifting and elimination in C464](../../claims/Yin_C_A0464_v1.md#keeping-both-corners-in-the-lifting) with R406 for source projection \(\bigoplus_v P_v I_{r_v}\) and target \(I_m\).
Restriction of scalars multiplies both sizes and traces by \(h\).
The corner correction terminates modulo \(p^k\) because the error is divisible by \(p\), and \(\ell^2\mid p^k-1\) clears the projection denominator.
All corner identities and the rational inverse persist under a group-ring map.
If the \(H_v\) inject, their averages retain trace \(1/|H_v|\).
Thus the first pivot contributes \(kh\sum_v(r_v/|H_v|)\log p\) and the Schur complement \(-p^{-k}I_{hm}\) contributes \(-khm\log p\).
The shears have logarithm zero by sign conjugation and [bounded multiplicativity](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) rescaled to the summed trace.
This gives the exact logarithm of the same invertible \(B\) for each map once \(k\) is chosen.
The integral group-ring matrix \(S\) of C644 (3) still reduces to \(I_{hm}\), and polar decomposition bounds its rank by the trace of the same source projection.
Its kernel has dimension at least \(h\eta\), ruling out an affiliated left inverse by multiplication by the kernel projection.
Both trace calculations extend to arbitrary targets by decomposing over right cosets of the image.

### Character projections and scalar factors

The identity \(xe=\zeta e\) gives the character coefficients with the positive exponent in \(eQ_{j,\chi}\).
Summing all extensions of \(\chi\) multiplies the coefficients on \(U_j\) by \(\ell^{2-j}\) and cancels them elsewhere by translation on the dual of \(U/U_j\).
This gives precisely the claimed sum of orthogonal idempotents with the correct denominator.
The total size requested is \(\ell^2(m-\eta)\).
The nested partitions permit whole rows for trivial \(H_v\), then blocks of size \(\ell\), then individual characters, leaving an unused character since \(\eta>0\).
A zero rank needs no block.
The graph of the twisting homomorphism in \(C\times U_{j_v}\) meets \(C\) trivially, so the partial linear map fixing \(x\) extends to a basis change of \(F_v\).
Doubling the regular action makes both translations and the implementing permutations even.

The maps \(\iota,\sigma\) land in the specified left modules because \(e\) commutes with the averages, and their composite on \(L\) is the identity by the matrix equation.
The relations \(D_i u_i=u_i eP_{v(i)}\) and \(z_i u_i^{-1}\in RD_i\) give the two required ranges for \(r,j\).
Multiplication by \(D_i\) selects just the corresponding summand in its row, giving \(rj=1_P\).
The order of right multiplication on rows therefore gives \(XY=eI_m\).
Both multipliers lie in the corner, so its complement annihilates them without any global centrality of \(e\).
The unused projection has identity coefficient \(\ell^{-3}\) in its nonzero entry and satisfies \(DY'=0\), proving (3).

Multiplication on the finite field is faithful and preserves group support coefficientwise.
Each \(d_i\) has coefficient \(-\ell^{-d}\) at a nonidentity element supported only in coordinate \(i\).
The other diagonal idempotents annihilate it by \(T_i(1-T_i)=0\).
Conjugacy and cancellation give matrix units even when \(p\) divides \(d!\).
Their linear independence and the product group basis prove injectivity.
The complementary idempotent then gives (4), with \(\Phi(D)\) supported in \(F_*\).
Only the detecting idempotent needs this support condition.

### The groups and the quantifiers

I checked [Robinson 3.2.1](../../literature/pdf/Rob96.pdf#page=88) for every degree at least five used here and [6.4.1–2](../../literature/pdf/Rob96.pdf#page=203) for each pair of subgroup injections.
The alternating groups contain all the vertex images, \(C,U\) and finally \(J\), hence generate.
Any nontrivial kernel on one of them kills the common \(x\), then all of them.
This protects both \(H_v\) and \(F_*\) in every nontrivial image, so (4) survives by linear independence, also over every extension of the prime field.
Finite-dimensional direct finiteness excludes a nontrivial finite image.
Normal form embeds the nontrivial factors, so the resulting group is infinite.

For [C647](../../claims/Yin_C_A0647_v1.md#embeddings-for-amalgamated-products) I checked the finite subgroup case with R598 and [Brown, Dykema and Jung, v5, Corollary 4.5](../../literature/pdf/BDJ08--arxiv.pdf#page=20).
The groups are countable, the regular algebras have separable preduals and the traces agree on the finite-dimensional subgroup algebra.
Normal form annihilates alternating centered products under the subgroup expectation, first on polynomials and then by \(L^2\) approximation one factor at a time.
Thus the tracial amalgam is the group von Neumann algebra of the amalgamated product.
Tensoring with the finite regular representation handles direct products.
For the maximum metric on the vertex set of the product Cayley graph, projection takes geodesics to geodesics or points, and vertex fibres have diameter at most one.
[Carette, v3, Lemma 6.2](../../literature/pdf/Car11--arxiv-v3.pdf#page=16) applies in the forward direction at every finite amalgamation.
For finitely many primes the common involution normally generates each factor through its alternating subgroup, so every restriction of a nontrivial map is nontrivial.

For a realized pattern, \(D_Z\) kills the prescribed lines and cannot kill others since it maps onto the realizing image.
Every vertex kernel is determined elementwise by those lines.
The quotient map is therefore an isomorphism on each attaching subgroup, including the final one with the same \(J\).
The compatible identities on the alternating groups give the asserted surjection, and in the reverse direction restriction preserves the pattern and hyperlinearity.
Finite presentation follows from the finite incidence diagram, the finitely many extra line relations and the finite attachments.

### Sources and limits

I checked [JZ26 v1, pp. 8–11](../../literature/pdf/JZ26.pdf#page=8), [Theorem 3.6](../../literature/pdf/JZ26.pdf#page=14), [Proposition 4.1](../../literature/pdf/JZ26.pdf#page=21) and [Lemma 4.8](../../literature/pdf/JZ26.pdf#page=29) against the recorded hypotheses.
For each fixed prime, the existence ranges overlap for large \(h\), and \(m\ge3q^{1680}/(\ell+1)^2\) gives \(q^{1680}-m<m\ell^2\).
The ranks are at most one, the distinct lines meet trivially and girth at least fourteen supplies both injectivity and hyperbolicity.
I accept these external results at the [recorded depth](../literature/JZ26/Yin_U001.md#the-matrix-identity-and-actual-parameters), without a fresh audit of the probabilistic estimates, prime distribution or developability theorem.
I also accept the cited hyperbolicity and tracial embedding results without rechecking the stronger combination theorem or the free entropy estimates.

I verified the prior character construction in [JZ26, pp. 15–20](../../literature/pdf/JZ26.pdf#page=15), the [finite field representation on p. 5](../../literature/pdf/JZ26.pdf#page=5) and the adaptation of [Ope26a, (4.18)–(4.25)](../../literature/pdf/Ope26a.pdf#page=13).
Both Ope26a and [JZ26, Proposition 2.1](../../literature/pdf/JZ26.pdf#page=2) attribute the finite-factor reduction to Dykema and Juschenko.
I checked that attribution in the cited works and the explicit proof here, without relying on or auditing the earlier paper or assessing priority.
I found no unresolved mathematical dependency in this scope.
The result gives neither a hyperlinear image satisfying (2) nor scalar failure on the original \(N\).
The simultaneous failures do not separate the properties in A0008.
This review makes no Task completion finding.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0648_v1.md#statement) | All quantifiers, fixed witnesses, finite sets of primes, conditional overgroups and the pattern equivalence. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0648_v1.md#argument) | Whole argument including (1)–(4), all attachments, the maps in both directions and source applicability. |
| [Finding](#finding) | [A0007 v4](../../tasks/Yin_T_A0007_v4.md#upgraded-question) | Hyperlinearity, subgroup restriction and determinant conventions. |
| [Finding](#finding) | [A0008 v2](../../tasks/Yin_T_A0008_v2.md#original-question) | Integral group matrices, trace, pivot condition and scalar failure. |
| [Finding](#finding) | [C644](../../claims/Yin_C_A0644_v1.md#statement) | Part 1 and (1)–(5) for arbitrary vertex images and the large examples. |
| [Finding](#finding) | [C464](../../claims/Yin_C_A0464_v1.md#integral-elimination) | Corner identities and fixed elimination under group maps. |
| [Finding](#finding) | [JZ26](../literature/JZ26/Yin_U001.md#the-matrix-identity-and-actual-parameters) | Local embeddings, geometry and existence parameters for each prime. |
| [Finding](#finding) | [Robinson 3.2.1](../../literature/pdf/Rob96.pdf#page=88) | Simplicity in all required degrees. |
| [Finding](#finding) | [Robinson 6.4.1–2](../../literature/pdf/Rob96.pdf#page=203) | Normal form and embedded factors. |
| [Finding](#finding) | [C647](../../claims/Yin_C_A0647_v1.md#embeddings-for-amalgamated-products) | Hyperlinearity under products with finite groups and amalgamation over finite subgroups. |
| [Finding](#finding) | [Carette 6.2](../../literature/pdf/Car11--arxiv-v3.pdf#page=16) | Hyperbolicity of the finite amalgams. |
| [Finding](#finding) | [JZ26, §§2.1 and 3.3](../../literature/pdf/JZ26.pdf#page=16) | Module maps, orthogonal characters, prime field descent and finite-factor attribution. |
| [Finding](#finding) | [Ope26a, §4.5](../../literature/pdf/Ope26a.pdf#page=13) | Matrix units, complementary idempotent and scalar conversion. |

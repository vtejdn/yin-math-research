---
author: Yin
---

# Independent review of constant shifts and regular annihilators of a spectral band

## Whole-proof finding

At 2026-12-12T20:28 UTC I independently reviewed for Yin the entire statement and argument of the working-tree [C_A0394 v3 candidate](../../claims/Yin_C_A0394_v3.md#decision-regular-band-annihilators).
I was assigned the fixed candidate and its review scope in a separate Codex context and took no part in development or repair.
I received no draft, development discussion, author defense or prior verdict on v3.
I first reconstructed the argument from its hypotheses and mathematical inputs and formed my findings before consulting the earlier reviews cited below.
I found the proof complete at its stated scope and the source coverage adequate.
The general assertions hold for arbitrary discrete \(H\), while the application to the two specified projections assumes the stated Ope26e construction and estimates.

### The two rank bounds

Simultaneously rescaling the operator and the shift by the reciprocal square root of the sum of the squared coefficient norms preserves the kernel.
No adjoint relation on \(\Lambda\) is used.
The substitution \(v=hu\) has inverse \(u=h^{-1}v\) fixing \(H'\).
For the new labels, the first ordered differences are conjugated by \(h\) and the second are unchanged.
Restriction of left convolution to each right coset of the old group gives the same operator, so extension preserves all old kernel traces.

For the first compressed block the two positive sums \(M,D\) are bounded by the input and output projections respectively.
They have equal ordinary trace \(t=\|Y\|_2^2\).
In \(Y^*Y\) the diagonal terms combine at the identity and the remaining coefficients are pairwise orthogonal in the group variable.
The sum of their squared norms is
\[
 \operatorname{Tr}(D^2)-\sum_i\operatorname{Tr}((d_i d_i^*)^2).
\]
Including the identity coefficient gives at most \(2t\).
The support Cauchy–Schwarz estimate now gives rank at least \(t/2\) for \(t>0\), and the inequality holds also for \(t=0\).
The opposite block uses the other difference injection.
The two input subspaces are orthogonal, as are the two output subspaces, so both ranks and squared norms add.
The diagonal blocks of the identity coefficient of \(B^2\) are both \(I_N\) by normalization and distinctness.
This proves all parts of (1) with the unnormalized matrix trace.

For (2), put \(a=\operatorname{tr}Q\), \(b=\operatorname{tr}Z\) and \(c=\operatorname{rk}C\).
The two support subtractions defining \(Q_0,S\) are valid because \(C=(1-Z)CQ\).
The sign unitary preserves \(Q\) and exchanges the two kernels.
Adding and subtracting the kernel equations identifies their intersection exactly, with trace \(a-c-\operatorname{rk}((1-Z)BQ_0)\).
Both kernels are orthogonal to the range of \(QBS\), since \(B=B^*\) and \(SBq_\pm=0\).
Their join thus has trace at most \(a-\operatorname{rk}(QBS)\).
In the squared norms of \(QB\) and \(BQ_0\), the losses upon compression are at most \(b+c\) and \(b\) respectively, by (1).
Each rank subtracted above is therefore at least \((a-b-c)/2\).
The projection dimension formula gives \(2\operatorname{tr}(q_+)\le a+b\), as needed.
This remains true for a negative lower bound on either rank and requires no commutation of \(Q\) with \(Z\).

### The actual common kernel

The second row in (3) prescribes the primed pair.
The last component of the first row then forces \(y=v^*(A')^*x=X^*x\), leaving exactly \((T-\Lambda)x=0\).
The graph map has a bounded inverse on its image and its polar decomposition preserves the kernel dimension.
The isometric duplication of the old graph gives the stated factor \(1/2\) in the joint projection.
The mixed blocks have zero identity coefficient because the old graph projection has coefficients in \(\Gamma\) and \(hu\notin\Gamma\).
The two diagonal coefficients agree by traciality.
Thus the support used for the free product identity is exactly \(L\oplus L\), even if \(L=0\).

The projection to the first coordinate of \(L\) has image \(V\) and kernel \(0\oplus Z_0\), giving the asserted parametrization and dimension \(r+d\).
On the doubled space the second row has image precisely \(L\), since the primed input alone fills it.
The first row contains the entire orthogonal summand \(Z_0\oplus Z_0\) in its image by varying the two vertical coordinates alone.
Subtracting this summand before taking closure leaves exactly the two displayed compressed components.
Here \(D_0 C_0=0\), so the constant matrix satisfies the support conditions of (2).
The remaining rank is at least \(r-d\), giving at least \(r+d\) in total, also when \(d\ge r\).

I checked [C7 v13, equation (4)](../../claims/Yin_C_A0007_v13.md#two-rows-on-the-support-of-their-common-kernel) and used its [independent review](Yin_R_A0020_v13.md#whole-finding) for the unchanged free projection argument.
The two rows are bounded over the two vertex algebras with \(4N\) common inputs and trivial edge group.
Right multiplication of both rows by \(Q_L\) adds exactly the range of \(1-Q_L\) to their common kernel.
The expectation of the enlarged common kernel projection then has full support and is invertible in the finite-dimensional base.
Thus the [BBL21 input](../literature/BBL21/Yin_U001.md#general-base-algebra-and-the-a0001-strategy-interface) applies after trace normalization to the complements of the two individual kernel projections.
The [trace calculation](../literature/BBL21/Yin_U001.md#trace-calculation-in-the-preprint) verifies the shifted kernels used in Theorem 3.5(vii) despite the notation in Remark 3.3.
Restoring the trace scale gives joint kernel trace at most \(2(r+d)-2(r+d)=0\).
Faithfulness proves injectivity for every shift and the scalar shifts exclude every atom.

### The holomorphic relation and its translations

The constant inclusion of an active summand intertwines the terminal projections.
Each restricted coefficient remains a nonzero scalar multiple of a unitary.
The restricted band is infinite since it is separated and nonzero and the restricted operator has no eigenvalues.
When the restricted projection is the identity the row already vanishes.
Otherwise I checked the [v2 resolvent calculation](../../claims/Yin_C_A0394_v2.md#rank-loss-for-the-complementary-resolvent) with the actual projection \(Q_b\) off the commutator range.
Left multiplication by \(u\) changes terminal membership only at the identity, and \(H\) preserves it, giving both signs in (4).
For the small windows \(E\le p\) one has \(Q_b bPE=Q_b P bE=0\).
Consequently the image of the tested column has norm bounded by \(\|b\|\|R(s)\|\varepsilon\).
Injectivity at one spectral point gives a uniform lower bound on a small closed interval about it by norm continuity and compactness of the input unit sphere.
As \(\operatorname{tr}E=\operatorname{Tr}_r((J^*E)(J^*E)^*)\le r\|J^*E\|^2\), covering that interval costs \(O(r\varepsilon)\) in trace.
This contradicts spectral support, including at a band endpoint.

The infinite compact spectral subset has a limit point inside the connected complement of the remaining real spectrum.
The identity theorem applies to each full minor.
At \(s=1/z\), one rescales the second group of columns by \(1/z\) and uses \(b(1-p)=b\) to obtain the matrix in (5) after applying \(Q_b b\).
The maximal minor construction gives one nonzero germ component and annihilation by each output coordinate.
Every row is holomorphic on the same small disk by the norm resolvent series, so vanishing of the germs gives simultaneous vanishing there even for uncountable \(\Gamma\).
The zero matrix permits a constant pair.
Removing a common zero preserves the finite-dimensional image requirement by continuity.

Right translation moves coefficient \(g\) to the identity.
The term from commuting \(P\) through \(X D_g J\) survives only for \(g=1\), and commuting \(1-zT\) through \(P\) contributes \(+z[P,T]\).
These give exactly (6).
For each fixed \(g\) the translated image under \(b\) lies in the sum of a bounded image of the old finite-dimensional space and the commutator range.
This needs no finite support of \(b\) and no common space for all translates.

In first order the positive and negative degrees separate \(c_i(v_0-w_0)\) and \(-c_i^*w_0\).
At second order the nonidentity terms of degree zero arise only from \(X^*X\) and \(XX^*\), with only the former contributing to the second entry.
The two sets lie in \(u^{-1}Hu\) and \(H\) and meet only at the identity before that exclusion.
Each chosen coefficient has a unique ordered pair, also when one label is the identity.
The lower orders vanish in both entries at these positions, validating both divisions and (7)–(8).
A nondiagonal initial pair gives a nonzero first component with zero second by (7).
For a nonzero diagonal initial pair, \(-c_i c_j^* w_0\ne0\) for any \(i\ne j\), giving the same conclusion by (8).
Invariance under every \(c_i\) is reducing by finite-dimensional unitarity up to scale.
Irreducibility therefore gives the entire first copy, and one invertible \(c_i^*c_j\) gives the entire diagonal.

The resulting basis matrix is invertible over scalar holomorphic germs by its nonzero determinant at zero.
The finitely many constant pairs \((0,e_j)\) then give one finite-dimensional space containing every Taylor coefficient of their images under \(b\).
All \(bT^kJ\) consequently lie in a finite-dimensional space of maps.
A nontrivial scalar polynomial dependence extends by right translations from the identity fiber to the full space.
The polynomial in \(T\) has dense range since the kernel of its adjoint is supported on finitely many real roots and each has zero spectral projection.
Boundedness forces the row to vanish on the summand.
This argument works for each active summand of any chosen decomposition, and \(p\le E_W\) proves the reverse implication.

### Regular projections and coordinate images

For a bounded \(Y\) the restriction to its kernel complement is injective, so finite complex rank of \(Y(1-k)Pk\) gives finite complex rank of \((1-k)Pk\) without a bounded inverse.
Taking adjoints gives the other block, and using \(Y^*\) gives the closed range projection.
The terminal calculation and the product rule start this argument for every finite group-ring system.

I checked the [finite graph construction](../../claims/Yin_C_A0158_v2.md#coordinate-projections-of-finite-systems) and the [JZ19 regularity input](../literature/JZ19/Yin_U001.md#regular-closure-definitions).
Positive definiteness and zero padding give the same support projections and relative inverses in rectangular matrices over the closure as in the affiliated algebra.
The graph equations force \(y\in\operatorname{rp}(x)U_\Gamma\) and \(xy=\operatorname{lp}(x)v_0\), and conversely the relative inverse supplies such a \(y\) with a witness since \(x^*U_\Gamma=\operatorname{rp}(x)U_\Gamma\).
This includes \(x=0\).
Each expression and its adjoint use finitely many operations, so this part of C158 extends to arbitrary discrete groups without invoking its countable subgroup results.
The affiliated system kernel is \(kU_\Gamma^m\) by the same support identities.
Equality of the retained right modules identifies their orthogonal projections, giving \(q=\operatorname{lp}(Dk)\).
The two bounded projection arguments therefore apply to every regular projection.

For an affiliated row the initial support \(q=b^{[-1]}b\) is bounded and regular.
The equation \(bp=0\) implies \(qp=0\), so applying the bounded result rowwise gives \(qE_W=0\) and \(bE_W=0\).
For (9), if a regular projection \(q_1\) dominates \(\operatorname{lp}(Dp)\), then \((1-q_1)Dp=0\) gives \((1-q_1)DE_W=0\) rowwise.
Conversely \(Dp=DE_Wp\) gives domination by the regular left support of \(DE_W\).
Taking \(D=I_N\) gives the membership equivalence.
For auxiliary systems the projection of the closed coordinate image is regular by the same matrix identities.
Its trace is at least \(\dim W\) under the stated inclusion, and separation and nonemptiness give \(p\ne0\).
The affiliated image is exactly the right module of that projection, even when the Hilbert space coordinate image is nonclosed.

### Source applicability and the two projections

I checked the 23 September 2026 [Ope26e original](../../literature/pdf/Ope26e.pdf#page=4) at pp. 4–6, 68–69 and 73.
I used the [v2 independent finding](Yin_R_A0336_v2.md#whole-proof-finding) for the unchanged orientation, presentation, diagram and weight checks and the [v1 independent finding](Yin_R_A0336_v1.md#whole-proof-finding) for the original trace and compression inputs.
Inversion preserves matrix coordinates, and the substitution \(\sigma=a_\sigma u\) eliminates \(u\) from the alternating relators.
The length-two and length-four exclusions give distinctness and the two ordered difference injections after conjugating the first differences.
The nonzero weights are scalar multiples of unitaries and a single such weight of vanishing norm could not yield spectrum near one.
Equations (10.20)–(10.21) give a separated nonempty band with projection \(p_0\) in the reduced matrix algebra.
At the same sufficiently large parameter the [v1 trace formula](../../claims/Yin_C_A0394_v1.md#statement) gives \(0<\operatorname{tr}(p_0)<1/2\).
It cannot equal the active constant projection of integer trace.
If its commutator had finite rank, applying the bounded result to the rows of its complement would give that equality.

Proposition 2.2 uses this same trace convention.
Its corner inverse gives \(e=\operatorname{lp}(Up_0)\) with the same trace, so \(e\ne1\).
After adjoining \(F_N\) the cyclic factor persists, and the coset copies preserve \(p_0\) and the active summands.
Thus \(be=0\) gives \(bUE_W=0\) by the regular row result in the enlarged group.
For \(0\ne x\in W\), the distinct free letters give \(Ux\ne0\).
The [Lin93 Theorem 1.3 inspection](../literature/Lin00/Yin_U004.md#the-division-ring-and-free-field-assertions-are-separate) applies with the free group itself as normal subgroup and trivial quotient.
Its affiliated inverse persists on the subgroup cosets, proving \(b=0\).
Adjoints give the other side, and the complement of any regular dominating projection must vanish.
Hence \(e\) is outside the regular closure.

Both groups are finitely generated under the preprint hypotheses.
I checked the needed implication of [C131 v1](../../claims/Yin_C_A0131_v1.md#decision-group-algebra-criterion), also independently covered in [R172 v2](Yin_R_A0172_v2.md#whole-finding).
Writing finite-rank operators as algebraic tensors of two \(L^2\) factors turns the right commutators into balancing relations.
In the affiliated tensor product over the group ring the two outer units cancel, giving the equalizer identity for the same element.
The regular-ring dominion assertion of [JZ19, Proposition 4.2](../literature/JZ19/Yin_U001.md#epic-rank-linearization) then puts that element in the regular closure.
Thus no fraction pair and tuple can witness the unrestricted equation for \(e\), or for at least one entry of \(p_0\) since membership of every entry would give matrix membership.

I accepted the identified external theorems at the checked interfaces without a new audit of their proof chains.
The preprint's geometric construction and simultaneous sampling remain assumed.
The finding excludes these specific projections as examples in the regular closure outside the division closure.
It leaves open the [A0003 deletion question](../../tasks/Yin_T_A0003_v3.md#contract) and the [A0001 integer-dimension question](../../tasks/Yin_T_A0001_v1.md#contract) for arbitrary matrices.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Whole-proof finding](#whole-proof-finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Whole-proof finding](#whole-proof-finding) | [Statement](../../claims/Yin_C_A0394_v3.md#statement) | All constant shifts, separated spectral sets, both row classes, least regular dominators, coordinate images and both conditional applications. |
| [Whole-proof finding](#whole-proof-finding) | [Argument](../../claims/Yin_C_A0394_v3.md#argument) | Whole proof through (1)–(9), all kernel, germ and module cases, source interfaces and limits. |
| [Whole-proof finding](#whole-proof-finding) | [C7 v13](../../claims/Yin_C_A0007_v13.md#two-rows-on-the-support-of-their-common-kernel) | Two-projection dimension formula and equation (4) for the actual expected support over the trivial edge. |
| [Whole-proof finding](#whole-proof-finding) | [C394 v2](../../claims/Yin_C_A0394_v2.md#decision-reviewed-finite-band-rows) | Terminal commutators, resolvent argument, free cyclic factor, labels, weights and separated upper spectrum. |
| [Whole-proof finding](#whole-proof-finding) | [C394 v1](../../claims/Yin_C_A0394_v1.md#decision-reviewed-band-comparison) | Small unnormalized trace and identification of the original scalar compression. |
| [Whole-proof finding](#whole-proof-finding) | [Ope26e](../../literature/pdf/Ope26e.pdf#page=4) | Proposition 2.2, (10.17), (10.20)–(10.21) and the specified application in §11 under the assumed construction. |
| [Whole-proof finding](#whole-proof-finding) | [C158 v2](../../claims/Yin_C_A0158_v2.md#coordinate-projections-of-finite-systems) | Relative inverse graphs and coordinate images with the countability restriction examined for this use. |
| [Whole-proof finding](#whole-proof-finding) | [JZ19](../literature/JZ19/Yin_U001.md#regular-closure-definitions) | Positive definite involution, iterative regular closure, matrix regularity and relative inverses. |
| [Whole-proof finding](#whole-proof-finding) | [Free-group case](../literature/Lin00/Yin_U004.md#the-division-ring-and-free-field-assertions-are-separate) | Lin93 Theorem 1.3 for a nonzero free group ring element in the actual affiliated algebra. |
| [Whole-proof finding](#whole-proof-finding) | [C373 v3](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Subgroup inclusion and preservation of affiliated inverses. |
| [Whole-proof finding](#whole-proof-finding) | [C131 v1](../../claims/Yin_C_A0131_v1.md#decision-group-algebra-criterion) | The unrestricted finite-rank equation implies regular-closure membership for the same element and any finite marking. |

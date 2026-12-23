---
author: Yin
---
# Purity under the diagonal action and simultaneous double coset independence

## Finding

At 2026-12-23T15:56 UTC I independently reviewed [C1435 v1 through its initial decision](../../claims/Yin_C_A1435_v1.md#decision-initial) of 2026-12-23T15:53 UTC for Yin.
I was a separate agent outside proof development.
I read the fixed proposal and its mathematical prerequisites, forming my conclusions before consulting the findings on those prerequisites.
I received no proposer discussion, defense or earlier review of this submission.
The full argument establishes purity for every left module, both right flatness assertions and all the group algebra consequences.
I found no gap requiring correction.

### Restriction and the boundary test

Right multiplication by \(u\otimes v^{\rm op}\) for \(u,v\in R\) preserves the two spans by acting on the right of the first factor and on the left of the second.
In (4) the simultaneous injectivity of C1432 separates all double cosets from the identity one.
Within \(HK\), the left \(D_{H\cap K}\)-independence of the chosen units in \(D_K\) makes the coordinates of \(1\otimes b\) lie in \(D_{H\cap K}\).
The right basis for \(KJ\) gives the other equality with the sides reversed.
The two adapted \(E\)-bases then make both submodules in (5) coordinate sums in the same free right \(A\)-module.
Their intersection is the sum on the common coordinates even after replacing every copy of \(A\) by \(V\).
This justifies (5) without any flatness assumption on \(V\).

A kernel class lifts to a boundary by the degree-zero presentation in C1433.
Different connected components use disjoint boundary colors, so one component already detects a nonzero class.
At each vertex the two inserted units cancel by balancing over \(\Lambda\) in the boundary test.
The outside multiplication transports the entire test isomorphically to the conjugate pair, allowed because the minimum ranges over all pairs.
Both operations preserve endpoint trees.
After restricting the formal labels to \(K\), (5) applies at each color.
The summed class over \(\Lambda_K\) maps to the nonzero class over \(\Lambda\), which suffices without assuming injectivity of that map.
For \(K=1\) the two faces coincide after forgetting colors and balancing over \(A\).

### Detecting a degree

For nontrivial \(K\), write \(N=\ker\chi\) and take \(L=H\cap K\) or \(J\cap K\).
If \(\chi(L)=d\mathbb Z\) with \(d>0\), the chosen lift normalizes \(D_{L\cap N}\) and its powers have distinct degrees in the ambient series ring.
The skew Laurent ring lies in \(D_L\) and contains \(R_L\), so its fraction ring is \(D_L\).
Positivity of \(d\) preserves lower bounds in the ambient expansion, and uniqueness of inverses gives agreement of the two expansions.
The zero-image case uses only \(D_N\).
Thus even for infinitely generated \(L\) the term projections preserve the required spans.
For an edge of degree \(\lambda\), face zero changes \((p,q)\) to \((p+\lambda,q-\lambda)\) and retains height \(p+\lambda\), while face one retains height \(p\).
Consequently each refined boundary component lies in the smaller space.

The decisive clearing takes place on a finite presentation of the boundary itself.
The terms \(f_i,h_j\) belong to \(D_H,D_J\) respectively, so their outside actions descend to \(X_{H,J}\otimes_\Lambda V\).
The second action sends \(b\) to \(b h_j\), giving exactly the shift \(i+j\) in the convolution after forgetting colors.
If every projected class vanished there, summing the finitely many cleared degrees would annihilate the original class under \(f\otimes h^{\rm op}\).
Its inverse acts on that same space.
This proves detection without summing an infinite family in the quotient.

By C1431 each missing summand or finite replacement by strictly smaller children lowers the weight.
Equality forces a single surviving pair with both formal degree sets singletons.
All old colors therefore occur, and a second height at any one of them would exceed the maximum.
The normalized tree forces constant height, including when other edges are loops.
The two identity labels force both endpoint degrees to vanish, contradicting surjectivity on the generators of \(K\).

### Consequences and source scope

By right flatness of \(S\), first Tor of the quotient injects into the kernel in (2), and naturality of (2) transfers preservation of injections to \(X_{H,J}\).
For \(E=k\) in the group algebra case, translating by \(p^{-1}\) takes \((Hp,qJ)\) to \((H,pqJ)\).
The remaining action of \(H\) gives the stated orbits with stabilizers \(K_g\).
The translates indexed by \(K_g\backslash G\) thus give precisely the induced module in the proof, including the identity summand for \(J=H\).
For trivial coefficients the relation becomes \(a x\otimes b=a\otimes x b\).
Since \(D_{K_g}\subseteq gD_Jg^{-1}\), inverse balancing is available on both factors.
The same calculation on the codomain yields multiplication into \(D\), recovering C1432.

I checked the cited arguments at the scopes below and found the source identifications adequate.
I used the recorded source inspections for the conventions and tree order without reauditing the external proofs.
This finding concerns C1435 alone.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1435 statement](../../claims/Yin_C_A1435_v1.md#statement) | All subgroup pairs and left modules, purity, flatness of submodule and quotient, (3) and both specializations. |
| [Finding](#finding) | [C1435 argument](../../claims/Yin_C_A1435_v1.md#argument) | Whole proof, including (4)–(5), transport, restriction, detection in the original tensor product, descent and orbit decomposition. |
| [Finding](#finding) | [C1431](../../claims/Yin_C_A1431_v1.md#decision-reviewed-positive-tor) | Cyclic condition, formal restriction, tree weight and strict homogeneous term bound. |
| [Finding](#finding) | [C1432](../../claims/Yin_C_A1432_v1.md#decision-reviewed-double-cosets) | Simultaneous injective multiplication, single-sided independence and subgroup series restriction. |
| [Finding](#finding) | [C1433](../../claims/Yin_C_A1433_v1.md#decision-reviewed-diagonal-flatness) | Diagonal ring, relative complex, vertex changes, paired degree projections, height descent and ambient right flatness. |
| [Finding](#finding) | [C1430](../../claims/Yin_C_A1430_v1.md#decision-reviewed-bar-heights) | Common Laurent denominators on the two prescribed sides and finite convolution after forgetting colors. |
| [Finding](#finding) | [JZLA20, Hughes freeness](../literature/JZLA20/Yin_U001.md#hughes-free) | Sections 1.1 and 3.3 on cyclic tests for finitely generated subgroups. |
| [Finding](#finding) | [JZLA20, trees](../literature/JZLA20/Yin_U001.md#rational-complexity) | Section 4 on the order and operations used for formal expressions. |
| [Finding](#finding) | [Lin06](../literature/Lin06/Yin_U001.md#crossed-product-and-ore-conventions) | Crossed product conventions and the sides of the Ore condition. |

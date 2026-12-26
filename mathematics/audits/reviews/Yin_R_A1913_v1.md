---
author: Yin
---

# Two periods, a common positive form and periodic left cosets

## Finding

At 2026-12-26T11:27 UTC I found that the full [argument](../../claims/Yin_C_A1946_v1.md#argument) establishes the [statement](../../claims/Yin_C_A1946_v1.md#statement) of [C1946 v1 as submitted at 2026-12-26T11:24 UTC](../../claims/Yin_C_A1946_v1.md#decision-initial).
I reviewed it for Yin as an isolated agent outside proof development.
I formed my mathematical findings from the fixed statement and argument, the relevant Task contracts and the cited mathematics before consulting the selected decisions and review coverage of the seven direct dependencies.
I received no prior verdict on C1946, development discussion, draft or author defense.
The conclusion assumes [A0001](../../tasks/Yin_T_A0001_v1.md#contract) on **all** torsion-free groups and the periodic input of C1943.

### The two subgroup actions

The rank premise makes the nonzero group-ring element \(u\) injective since its kernel trace is an integer strictly below one.
By C1937, inversion of the least coset for \(X\) under \(\alpha\) gives \(\alpha(B)=A=rBr^{-1}\).
As \(K\le A\), both \(J\) and \(RJ=\alpha K\) lie in \(B\).
Then \(P'\le B\) and \(P'\) contains \(r^{-1}Kr\), so C1943 gives \(\langle P,P'\rangle=B\).

C1943 permits transport and joint realization of \(W,R(W)\) in \(E_P\).
For \(U=W^{-1}R(W)\), conjugating \(\alpha(X)X\) by \(W^{-1}\) gives \(4U\alpha(r)\alpha(U)r\), so \(rU\alpha(r)=\alpha(U)^{-1}/4\).
The bounded transform commutes with two-sided unitary translations.
Thus every Fourier label \(z\) of the bounded transform of \(U\) belongs to \(P\) and satisfies \(rz\alpha(r)\in\alpha(P)\).
The two cosets are \(P\) and \(P'z\), with intersection \(Cz\).
Fourier restriction and the inverse bounded transform place \(Uz^{-1}\) in \(U_C\), hence in \(E_P\cap U_C=E_C\).

With \(a=z\alpha(r)\in r^{-1}\alpha(P)\) the conjugation by \(F=ab\) sends \(P\) to \(P'\) and \(P'\) to \(zPz^{-1}=P\).
The equality \(4V\rho(V)F^2=1\) places the group label \(F^2\) in \(C\).
Projection to the auxiliary cyclic factor gives \(\langle C,F\rangle/C\cong C_2\).
If \(\langle C,F\rangle\) were torsion-free, its amalgam with a realizing group of \(V\) over \(C\) would be torsion-free by the vertex stabilizer argument used in C1943.
The subgroup inclusions preserve the affiliated identity \((2VF)^2=1\) and agree on \(U_C\).
In the amalgam the complex division criterion would force \(2VF=\pm1\), impossible since its bounded transform has nonempty support in \(CF\), disjoint from the identity.
This uses no rank assertion on the auxiliary group with torsion.
Since \(C\) is torsion-free, a nontrivial finite cyclic subgroup injects into \(C_2\), giving an involution \(lF\) with \(l\in C\).
Replacing \(z,V\) by \(lz,Vl^{-1}\) preserves \(U\), both exchanged subgroups and the square equation.
Now \(a\alpha(a)=e\) and \(\rho(V)=V^{-1}/4\).
The product \(\rho\sigma\) has inner factor \(a\alpha(r)^{-1}=z\), while \(R(W)=WVz\) gives \(\lambda(W)=zWV\).
C1943 gives \(\sigma^3=\mathrm{id}\).

By polar inversion the law of \(\log|V|\) is invariant under \(x\mapsto-2d-x\).
Finiteness of either part would give both finite and expectation \(-d\).
In the semidirect product by \(\mathbb Z\) we have \(W(Vt)=(z^{-1}t)W\).
Right multiplication by \(t\) preserves the singular law and \(z^{-1}t\) is unitary.
Thus the two operators meet the positive logarithm hypothesis of C1504 (1), which forces expectation zero at shift zero with no moment requirement on \(W\).
This contradiction excludes finite \(C\).
For locally indicable \(C\) the only finitely generated subgroup with finite abelianization is trivial, so C513 with complex coefficients gives an integrable positive logarithm throughout the actual division closure over \(C\).
It gives no such conclusion for all of \(E_C\).

### Coincidence and support of the two centers

In \(\mathcal T(W^*QW)\), the outside inverse factors cancel \(V^*,V\) and the factors \(z^{-1},z\) undo the conjugation in \(\lambda(Q)\).
Since \(W^*P_0W=1\), the orbit formula follows for both signs of the exponent by invertibility.
The laws of \(R^n(P_0)\) and \(R^n(P_0^{-1})\) are constant in \(n\), and fixed congruence by \(W\) preserves both bounds in measure by C872.
The two interval means are translation invariant since the relative size of a fixed shift's boundary tends to zero.
Normality of \(R\) permits composition on predual tests in the resolvent equation, so uniqueness fixes the first center \(H_0\) under \(R\).

At this center the resolvents are the orbit of a single bounded operator.
On the trace Hilbert space the action is unitary, and the orthogonal complement of the range of \(1-R\) is \(\ker(1-R^*)=\ker(1-R)\).
On a difference \(x-Rx\) each interval average has norm at most \(2\|x\|_2/n\).
Contractivity gives convergence to zero on the closed span, while both averages preserve the fixed space.
Thus both scalar limits agree against every bounded trace test.
These normal tests separate the two bounded means, so the first center also solves the second equation.
This step compares means of bounded resolvents without averaging any unbounded logarithm.

C872 now gives the same center \(H=W^*H_0W\) for the two congruent families and \(\mathcal T(H)=H\).
For \(n>0\), the coefficients of \(\mathcal T^n(1)\) use translates indexed from \(0\) through \(n-1\).
The inverse formula gives indices \(-n,\ldots,-1\) for \(\mathcal T^{-n}(1)\).
The respective means restrict to these two half-orbits, including the identity on the first side.
The subalgebra assertion applies separately to each, and Fourier restriction of the common bounded transform gives \(H\in U_I^\times\).
The fixed point equation gives \(\lambda(H)=V^*HV\).
Applying \(\rho\) and using \(\rho\lambda=\sigma\) gives \(\sigma(H)=(V^{-1})^*\rho(H)V^{-1}/16\), as required.

### Strict tails and the exchange

For \(Z=\sigma(H)^{1/2}H^{-1/2}\), the product \(\sigma^2(Z)\sigma(Z)Z\) cancels to one in this order.
The unitary polar factors of \(H^{1/2}V,\sigma(H)^{1/2}V\) give
\[
  4\rho(Z)=U_0^*H^{1/2}V V^{-1}\sigma(H)^{-1/2}U_1=U_0^*Z^{-1}U_1 .
\]
Thus \(\log|2Z|\) has symmetric law.
The clipping argument of C1922 only needs this symmetry and \(\sigma^2(2Z)\sigma(2Z)(2Z)=8\).
Let \(p\) be the mass strictly outside \([-T,T]\) for this logarithm.
Bounded invertible multiplicativity gives logarithmic determinant zero for the clipped product, and expansion of its difference from eight costs at most \(3p\) in rank.
The singular subspace strictly below eight meets the kernel of that difference trivially.
Its trace \(q\) therefore satisfies
\[
   q\le 3p,\qquad 0\ge -3Tq+3d(1-q).
\]
At \(T=s+d>0\) the upper tail \(p/2\) is the mass of \(|Z|>e^s\), at least \(d/[6(s+2d)]\).
On the low space of \(H^{-1/2}\) through \(e^{s/2}\), imposing that its image lie in the low space of \(\sigma(H)^{1/2}\) through the same threshold costs at most the latter high trace by polar decomposition.
The product norm there is at most \(e^s\).
The two discarded traces sum to the mass of \(H<e^{-s}\) and \(H>e^s\) by trace preservation.
This proves (3) with atoms allowed, also at \(s=0\), and rules out finite \(I\) since a finite-dimensional positive unit has bounded logarithm.

The proposed exchange would act trace preservingly on the generated subgroup algebra and interchange \(H\) and \(\sigma(H)\), sending \(Z\) to \(Z^{-1}\).
The law of \(\log|Z|\) would then have both centers \(0,-d\), hence period \(2d\), impossible for a probability on the real line.
Pointwise fixation would give the identity exchange.
In a free product or a direct product of the two indicated subgroups the isomorphism \(\sigma|_I\) and its inverse likewise define the excluded exchange.

### The case \(\alpha K=J\)

Here \(P=J\), \(P'=\sigma J\) and C1943 makes \(C=J\cap\sigma J\) invariant under \(\sigma\).
Invariance under \(\rho\) gives \(\lambda C=C\), hence \(I=C\).
The exchange exclusion forces nontrivial \(\sigma|_C\).
Trivial \(\rho|_C\) would give \(V^2=1/4\) in the division ring \(E_C\), hence \(V=\pm1/2\), contradicting logarithmic divergence.
In the abelian case the finite sum of translates of \(\lambda(h)-h=2f\) over the proposed finite group vanishes by reindexing.
Reindexing the translates of \(\rho(f)=-2d-f\) instead gives \(\sum_\delta\delta(f)=-d|G_0|\).
All sums are finite in the commutative measurable algebra, so no integrability is implicit.

Since \(RJ=J\) and \(z\in J\), \(\lambda J=J\).
Together with \(\lambda C=C\) this makes (4) a permutation of left cosets.
The polar unitary \(U_0=H^{1/2}V\lambda(H)^{-1/2}\) belongs to \(\mathcal N(C)\).
Thus \(T=WH^{-1/2}\) satisfies \(\lambda(T)=zTU_0\), and two-sided unitary covariance gives the same equation for \(T_0\).
Right multiplication by \(U_0\) acts unitarily on each \(xL^2(\mathcal N(C))\).
Consequently the squared Fourier mass at \(xC\) equals that at \(z^{-1}\lambda(x)C\).
The total is positive and finite, so every coset of positive mass is periodic.
If only \(xC\) is periodic, inversion of the bounded transform and right multiplication by \(H^{1/2}\) put \(W\) in \(xU_C^\times\).
Hence \(X\) is carried on \(r\sigma(x)Cx^{-1}\).
Minimality gives \(B\le xCx^{-1}\le J\le B\), and conjugating by \(x\in J\) gives \(C=J=B\) without normality.

### Source coverage and limits

I checked the applicable findings and bindings in [R1910](Yin_R_A1910_v1.md#finding), [R1904](Yin_R_A1904_v1.md#finding), [R1463](Yin_R_A1463_v1.md#finding), [R456](Yin_R_A0456_v1.md#finding), [R828](Yin_R_A0828_v1.md#finding), [R1887](Yin_R_A1887_v1.md#finding) and [R1906](Yin_R_A1906_v1.md#finding).
I rely on their coverage of the underlying results, including the division criterion and multiplicativity for bounded invertibles, without a new audit of the external proofs.
The initial selection has no separate support row.
For attribution of the Hilbert space calculation I checked the von Neumann mean ergodic theorem in [Tao's 254A Lecture 8, Theorem 2, equation (5)](../../literature/pdf/Tao08b/lecture-8.html) against the [source note](../literature/Tao08b/readme.md#taos-mean-ergodic-theorem-lecture).
The closed span of the two-sided orbit of one vector is separable and reducing.
The negative average uses the inverse unitary and differs from its average starting at zero by a term of norm at most \(2\|x\|_2/n\).
The submitted argument proves this step directly, so the lecture supplies attribution only.
Its citation is absent from the submitted text and can be added without changing the proof.
I found no unresolved mathematical dependency.
This finding gives no existence result for the input, no uniqueness of a periodic point and no completion verdict for A0001 or [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1946 v1 initial selection](../../claims/Yin_C_A1946_v1.md#decision-initial) | Fixed proposal of 2026-12-26T11:24 UTC and its seven direct dependencies. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1946_v1.md#statement) | All inherited hypotheses, (1)–(4), logarithms, subgroup restrictions, exchange exclusion and conditional consequences. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1946_v1.md#argument) | Whole proof including the index-two argument, similarity, common center, strict tails and periodic left cosets. |
| [Finding](#finding) | [C1943 v1](../../claims/Yin_C_A1943_v1.md#decision-reviewed-coset-period) | Representative and coefficient, generation of \(B\), invariance of the adjacent intersection, division and amalgamation in the index-two argument. |
| [Finding](#finding) | [C1937 v1](../../claims/Yin_C_A1937_v1.md#decision-reviewed-support-coset) | Least coset, inversion, Fourier restriction and two-sided covariance of bounded transforms. |
| [Finding](#finding) | [C1504 v1](../../claims/Yin_C_A1504_v1.md#decision-reviewed-affiliated-similarity) | Formula (1) at zero for \(Vt\) and a unitary with affiliated intertwiner \(W\) after the integrability reduction. |
| [Finding](#finding) | [C513 v1](../../claims/Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Part 2 for the actual complex division closure over the locally indicable subgroup. |
| [Finding](#finding) | [C872 v1](../../claims/Yin_C_A0872_v1.md#decision-reviewed-resolvent-center) | Existence and uniqueness for each interval mean under two-sided bounds in measure, congruence and subgroup inclusion. |
| [Finding](#finding) | [C1922 v1](../../claims/Yin_C_A1922_v1.md#decision-reviewed-orbit-products) | Proof of (3) from symmetry and the ordered product alone, including the determinant and rank estimates. |
| [Finding](#finding) | [C1939 v1](../../claims/Yin_C_A1939_v1.md#decision-reviewed-amalgam-tests) | Strict product tail comparison for the two square-root factors at the half threshold. |
| [Finding](#finding) | [Tao08b](../literature/Tao08b/readme.md#taos-mean-ergodic-theorem-lecture) | Attribution only for the locally proved Hilbert space convergence, checked against Theorem 2, equation (5). |

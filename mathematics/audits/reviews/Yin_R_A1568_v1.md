---
author: Yin
---
# Independent review of the free difference of a kernel coordinate

## Finding

At 2026-12-24T08:11 UTC I completed an independent proof inspection for Yin of [C1608 v1 through its initial decision](../../claims/Yin_C_A1608_v1.md#decision-initial).
I had no role in the proof's development.
In a separate context I received the fixed proposal and checked its mathematical inputs at their invoked scopes, without development dialogue, author defenses or prior findings on the submission.
Both individual equivalences, the injective witness for each stated exponent and the uniform equivalence hold as stated.

For a free pair, shifting the first input leaves the hypothesis on all pairs of centers intact.
In C1607 (5)–(6), the two ratios \(v_j/a\) sum to \(1+t/a\) at height \(t\), and each is at most one.
The sum of the two masses at radius \(r/2\) is therefore at least \(1-8/(rh)\), even if the individual lower estimates are negative.
Comparison at radius \(r\) gives \(h\le 8/(r\delta)\), so \(p_{Z_1+Z_2}(t,z)\le 2th\) gives (4).
The two conjugate group algebras are free by reduced words.
Multiplying \(D\) on the right by \(u\) preserves the singular law.

In either row the asserted integrality applies on the test group to both graph ranks computing the rank of \(X-z\).
For nonconstant \(X\) this rank must be one for every \(z\), so the compactly supported law has no atoms.
This gives a common small radius for the centers by compactness, and (4) applies with \(\delta=1/2\).
A bound on all real intervals gives domination by Lebesgue measure, and a complex disk meets the real line in length at most twice its radius.
A constant coordinate gives \(D=0\).
For injective differences the linear estimate bounds the moment by \(qL\int_0^\infty v^{q-1}e^{-v}\,dv\), also uniformly.

For the converse, at central order one C1394 supplies the scalar half projection by rational regular operations.
Its recursive construction needs only finitely many copies for the unknown fractional dimension.
C1396 supplies an injective positive integral matrix for each allowed \(\gamma\), with summed trace.
The product group is finitely generated, and in the finite presentation case it is recursively presented and hence embeds in \(U\).
Right cosets preserve the laws and the product trace.
The relative inverse equations of C837 impose exactly the required output on affiliated columns, and clearing rational denominators leaves the solutions unchanged.
Since \(T\) is square and injective, its affiliated inverse solves all \(n\) new equations.
Thus \(\pi P\) has affiliated image \(p\mathcal U\), giving support \(p\) for \(X\).

The lift \(P\pi^*X^\dagger L\) is bounded with squared modulus at most \(L/t\) and selected coordinate \(L\).
For an output \(\xi\) in the range of \(L^{\oplus n}\), the sum of the \(n\) prescribed preimages has norm at most \(\sqrt{n/t}\,\|\xi\|\) by Cauchy–Schwarz.
If \(\xi\) also belongs to the positive spectral subspace of \(T\) up to \(\sqrt{t/(2n)}\), spectral compression forces any preimage to have norm at least \(\sqrt{2n/t}\,\|\xi\|\).
The intersection in the proof is therefore zero.
Inside \(p^{\oplus n}\) the dimension left by \(L^{\oplus n}\) is \(n b_X(t)\), which dominates the product trace in (7) without requiring \(L^{\oplus n}\) to commute with the other projection.

Every pair of atoms has total mass at most one, including the two half atoms at zero.
C1607 gives injectivity even at equality.
Its lower estimate at \(2t\) gives \(2b_X(t)\), so taking \(t=e^{-v}/2\) gives
\[
 b_D(e^{-v})\ge n^{-1}b_T\big(e^{-v/2}/(2\sqrt n)\big).
\]
The bounded shift in \(v/2\) preserves the exponent.
Choosing \(\max(0,1-q)<\gamma<10^{-9}\) forces divergence by layer integration.

For uniformity, C1604 gives integrality on all torsion-free groups from the two stated premises.
The coefficient bound gives finitely many formal patterns.
After subselection the marked word tests give moment convergence and a torsion-free limit.
Rank continuity gives both weak convergence of the coordinate laws and convergence of the rank of \(X-\lambda\) for each fixed \(\lambda\) by C837.
If each coordinate is nonconstant, a scalar limit \(\lambda\) would force these ranks to drop from one to zero.
Shrinking disks of mass above \(1/4\) would give a limiting atom by comparison with fixed closed intervals, proving the uniform radius assertion.

Conversely C1604 supplies fully supported coordinates of vanishing norm at bounded complexity if continuity fails.
The graph column with entries \(I,(1+v)O\) has Gram operator \(I+O^*|1+v|^2O\), giving the stated compression by \(O\).
The direct product embeds back in \(U\), preserving the independent Haar variable.
For every \(s>0\) each level set of \(s/(1+s|1+v|^2)\) on the circle is finite, and the original law gives zero mass to \(s=0\).
The resulting free differences are injective, with moments at least \(|\log(2\|X\|)|^q\) once \(2\|X\|<1\).
The extra equation has fixed cost, contradicting uniformity.

The cited project results cover the substantive inputs, including the universal embedding at the scope of C413 and the implication for deletion in [A0003](../../tasks/Yin_T_A0003_v3.md#contract) via C1604 and [C447 (1)](../../claims/Yin_C_A0447_v1.md#statement).
I found no missing source input.
I used these established results at their indicated scopes without reauditing their full proofs or original external sources.
This review establishes the conditional criteria and witnesses only and makes no Task completion finding.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1608_v1.md#statement) | Both classes, all stated exponents, critical witness, density interpretation and uniform equivalence. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1608_v1.md#argument) | Whole proof including both constructions, the dimension and tail estimates, compactness and all invoked interfaces. |
| [Finding](#finding) | [C1607](../../claims/Yin_C_A1607_v1.md#decision-reviewed-free-concentration) | Common resolvent estimates (5)–(6), lower mass and exact atom formulas for a free pair. |
| [Finding](#finding) | [C837](../../claims/Yin_C_A0837_v1.md#decision-reviewed-projected-volumes) | Affiliated graph equations, coordinate images, rank differences and moment convergence. |
| [Finding](#finding) | [C1394](../../claims/Yin_C_A1394_v1.md#decision-reviewed-shared-center) | Scalar rational regular half projection at central order one, including the recursive case. |
| [Finding](#finding) | [C1396](../../claims/Yin_C_A1396_v1.md#decision-reviewed-endpoint-circuits) | Positive injective integral witnesses, both group classes and range of exponents. |
| [Finding](#finding) | [C1604](../../claims/Yin_C_A1604_v1.md#decision-reviewed-two-coordinate-tests) | Marked continuity, integral ranks, the consequence for A0003 and fully supported small coordinates. |
| [Finding](#finding) | [C413](../../claims/Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | Universality for recursively presented torsion-free groups. |

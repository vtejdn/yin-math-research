---
author: Yin
---

# Independent review of the spectral comparisons in C2632

## Finding

At 2026-12-30T23:58 UTC I independently checked the entire statement and argument of [C2632 v1](../../claims/Yin_C_A2632_v1.md#statement).
Both conclusions of Bordenave's Theorem 3 in v2 fail as stated.
Each of the two constructions for the continuous part works independently.
The enlarged integral example also refutes the closed-interval bound in v1.
I worked as an isolated reviewing agent outside proof development, with the fixed Claim, the original papers and the specified mathematical inputs.
I consulted no earlier review, source-unit assessment or development discussion.

### Hypotheses, normalization and the missing edge

I verified the edition identifiers in both PDFs and compared Theorem 3 on page 7 of each.
Both use **sums** of expected root spectral measures in their conclusions, even though the preceding random-root convention divides by the number of coordinates.
In every example \(a=u\) is the unique positive displacement and has height \(k=1\).
The leading square block is the identity, so \(p_*=1\) works.
The \(V_1\) columns there vanish and the compression discards both extreme displacements as required.
All supports are finite and symmetric.
Right invariance follows from constant coefficients or the product law.
For the action on page 6 the reverse coefficient paired with \(p_g(x)\) is \(p_{g^{-1}}(g^{-1}x)\).
The printed condition uses \(gx\) instead.
Every varying coefficient here is at the identity, so both identities hold.

The Gram row has squared norm \(3+2\cos t\in[1,5]\) on each Fourier fiber.
The other eigenvalue is zero with multiplicity one, while the compression has only the eigenvalue one.
This proves the claimed masses and the finite omitted logarithm.
For the direct sum with the extra line, \(K=5\), \(p_*=1\) and \(|V_0|=2\).
The v1 right side on \([-\epsilon,\epsilon]\), \(0<\epsilon<1\), is \(4\log(15)/\log(\sqrt2/\epsilon)\), tending to zero.
The interval lies in the added spectrum and the left side remains at least one.

In Example 3 of v2 the edge from \((u^{-1}x,0)\) to \((x,1)\) has mark \((p_{u^{-1}})_{01}=\overline{(p_u)_{10}}=1\).
Its lower endpoint is in \(V_0\), so the edge survives the deletion in §4.2 of both editions.
The second block at \(x\) has exactly the target label even when that label is at least \(2k\).
This violates Definition 3(i) for the proposed witness.

### Continuous parts and logarithms

In both constructions \(P_1=0\) gives \(\mu_1=\delta_0\).
Its continuous part qualifies with \(\gamma_1=1\), so v2 would give every \(0<\gamma<1/2\) for the continuous part of \(\mu\).
The norm bounds follow from \(5+\|D\|\), with \(\|D\|\le1\) and \(\|D\|\le 2+|\alpha|\), respectively.

On the line \(D_j>0\) excludes a kernel directly.
At fixed \(\lambda\ne0\), two consecutive first components determine the entire solution in both directions.
Tonelli's theorem bounds the sum over sites of the expected projection diagonals by two.
Stationarity therefore makes each expected site trace zero, proving atomlessness at every fixed energy.

Write \(Q\) for the second-coordinate projection on sites with \(s_j\le1/\log T\) and \(F\) for the spectral projection in (2).
The site condition is exactly \(D_j\le e^{-T}\) for \(T>e\).
The strict spectral inequality on the complement of the closed interval gives \(\ker(FQ)=\ker Q\).
The polar partial isometry is jointly stationary by functional calculus, with initial projection \(Q\) and final projection dominated by \(F\).
The summed stationary trace is cyclic by the translated matrix-entry sum in C1625, absolutely summable by Cauchy–Schwarz on the root row and column.
Thus \(\mu([-e^{-T},e^{-T}])\ge 1/\log T\).
The product of this lower bound with \((T+\log(c_1/2))^\gamma\) diverges for every \(c_1,\gamma>0\).
The integral of the negative part of the logarithm is at least \(T/\log T\).

For the lamp example the identity coefficient gives trace \(2^{-m}\) for each pattern on \(m\) distinct sites.
In any word a nonzero net shift has trace zero, so the expected diagonal in this bit model agrees with the group trace.
The factor \(1-(1+c)/2\) kills precisely the shift step entering a start.
Two starts and \(n-1\) intervening nonstarts give weight \(2^{-n-1}\) for each possible root position, recovering (8) of C1228 with \(n\) vertices.
Summing the positions gives the ordinary path trace and \(\sum_{n\ge1}n2^{-n-1}=1\).
The sine vectors yield \(n\) distinct eigenvalues, and the cosine grids remain dense after excluding finitely many values and all bounded lengths.
The nested intervals therefore select a point avoiding every atom with the asserted approximation rates.

The independent circle factor supplies uniform angle in each nonzero \(d\) fiber.
Zero is excluded by the determinant, and each other fixed energy selects at most two angles.
The countable mixture is atomless and faithfulness of the group trace gives injectivity.
Since the positive root is at least one, the negative root has modulus at most \(d^2\).
At the selected lengths the lower bound for the log Hölder test is
\[
  2^{-n-1}\big(2\exp(n^2)+\log(c_1/2)\big)^\gamma\longrightarrow\infty .
\]
The negative part of the logarithm has integral at least \(2^{-n}\exp(n^2)\) along the same subsequence.
Boundedness controls the positive part in both constructions.

These findings concern the stated comparisons and the indicated proof step only.
They use no estimate from the paper and give no verdict on its other results.
The divergent cases involve random site coefficients or nonintegral coefficients on a group with torsion.
They do not resolve the integral determinant questions in A0006 v2.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2632 v1 statement](../../claims/Yin_C_A2632_v1.md#statement) | All hypotheses and conclusions, including injectivity, masses, regularity and logarithms. |
| [Finding](#finding) | [C2632 v1 argument](../../claims/Yin_C_A2632_v1.md#argument) | Entire proof, including the extra coordinate, neighbor test and both continuous examples. |
| [Finding](#finding) | [Bordenave, arXiv:2606.03006v2](../../literature/pdf/Bor26--arxiv-v2.pdf#page=7) | Pages 3, 6–7, 10, 19 and 21, Definition 1, action, Theorem 3, Example 3, Definition 3 and the witness in §4.2. |
| [Finding](#finding) | [Bordenave, arXiv:2606.03006v1](../../literature/pdf/Bor26--arxiv-v1.pdf#page=7) | Pages 6–7 and 20, action, Theorem 3 with constants and interval restriction, and §4.2 witness. |
| [Finding](#finding) | [C1625 v1](../../claims/Yin_C_A1625_v1.md#removing-the-propagation-bound) | Summed stationary root trace and cyclicity only. |
| [Finding](#finding) | [C1228 v1](../../claims/Yin_C_A1228_v1.md#intervals-with-independent-bits) | Independent lamp word traces, shift orientation and interval weights in (8) specialized to one row. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Omitted-zero normalization and limits of the application to integral matrices only. |

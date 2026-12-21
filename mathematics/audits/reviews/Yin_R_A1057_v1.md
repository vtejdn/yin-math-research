---
author: Yin
---

# Independent review of the determinant bound for lifts of triangular reductions

## Finding

At 2026-12-21T14:30 UTC I independently reviewed for Yin the [statement](../../claims/Yin_C_A1100_v1.md#statement) and [complete argument](../../claims/Yin_C_A1100_v1.md#argument) of C1100 v1 at Git blob `a56de626db53ee149ec28d4842951f6968e8fee2`.
I worked in a separate agent context and took no part in developing the proof.
I formed my initial findings from the mathematics and necessary inputs before reading the assessment or earlier project reviews.
I received no development discussion or author defense.

The proof establishes all three parts, the closure assertions and the stated failures of (1) on the incidence examples.
The hypothesis ranges over all positive powers of the group.
Whether (1) implies the omitted-zero inequality for every integral matrix remains open, as does the converse from evaluation faithfulness.
This finding covers the Claim alone.

### From a negative logarithm to the integral tests

C1096 (4) applies because injectivity identifies the ordinary and omitted-zero logarithms, while a nonzero kernel forces the ordinary value to be \(-\infty\).
In changing the modulus, the tensor power used to approximate \(1/b^h\) is fixed before the approximation error tends to zero.
One can thus fix the chosen prime before constructing the tests on \(L^n=G^{jn}\).
At a nonzero kernel the limiting moment is the normalized support trace, strictly below one.
At full support the secants at zero decrease to the normalized logarithm, including a possible limit of \(-\infty\).
Both cases admit the fixed \(0<s<1\) needed in (3).

The spectral intersection at \(t/J\) costs at most the sum of the \(J\) tail traces.
After integration the exponential base in (3) is bounded by
\[
 u^{-(1+s)\alpha}(1+u)^s\big(m_s(X)+u m_s(pC)\big).
\]
The choice of \(u\) before \(\alpha\) makes this less than one, with \(\kappa\) independent of \(e\).
Every retained term has the required coefficientwise divisibility.
In particular \(a\lfloor\alpha n\rfloor-kn-1\ge 2n-a-1\) leaves a factor of \(p\) in \(I-F_n\) for large \(n\).

The logarithm of the number of Taylor lists is \(O(a^2\log a)\), whereas the logarithm of the number of binary strings grows as \(a^3\log 2\).
Removing a power of \(x\) preserves the order at one.
The frequency intervals for successive positive powers of \(x\) are disjoint, and the infinite order of \(g_i\) makes their group elements orthogonal.
The factor \(p^k(1-\epsilon)/M=p^e-1\) gives integral coefficients before exact division.
Each division costs \(O(e)\) in the logarithm of the coefficient norm, so all \(a\) divisions cost \(O(e^2)\).
The variance bound \(D_0/M\) is \(o(\epsilon)\).

### Rank losses, similarity and the logarithm

For \(H\), the coordinate restrictions lose \(O(v)\) in normalized trace.
The triangular recursion costs at most \(C v^{-d}\) in norm, hence the lower logarithmic tail decays at least as fast as a constant times \(\exp(-x/d)\) at depth \(x\).
The triangular formula supplies the zero mean.
For \(W\) the reciprocal moment calculation is scalar on each cyclic algebra.
The circle estimate gives the weighted second moment even at exponent \(1/2\), and \(2at\le1/2\) suffices for Cauchy–Schwarz in (5).

With the two choices of \(t\), the exponents per copy in the cutoff estimates for \(H\) and \(W\) are at most
\[
 a^{-2}(C_0c_2^2-\kappa c_2/16),\qquad
 a^{-2}(C_0c_2^2-\kappa c_2/8),
\]
respectively.
For \(H_n-A_n\) the exponent is at most \(-(3-s)\kappa\).
Replacing the two powers in their original order costs \(a+2a\) rank errors, and replacing the two final factors costs at most two more.
The norm estimate leaves exponential decay of rate at least \(13\kappa/16\) before the fixed prefactor, sufficient for (6).

Centering the diagonal logarithms changes no similarity.
The two exponential tail estimates for the centered indices cost a fraction \(O(\exp(-c n/e^4))\) because \(M'=C_3 e^2\).
For \(d=1\) no index changes.
The two conjugations agree off the changed rows and columns, and the truncated one amplifies the small norm by at most \(\exp(\kappa n/16)\).
These bounds give (8) with \(c_6\) independent of \(e\).

In (9), a nonzero vector above the threshold for \(|Z|\) that lies in \(\ker(Z-Y)\) cannot project to zero above the same threshold for \(|Y|\).
The missing trace therefore costs at most the normalized rank of the difference.
Integrating up to the norm bound for \(Z\) can only decrease the comparison integral for \(Y\).
The lower cutoff also handles an atom at zero.
The squared \(L^2\)-norm estimate uses the real trace \(1-\epsilon\) and the orthogonality in (7).
Thus the negative term has rate \(-\log(1-p^{-e})\), eventually smaller than both error rates.
Fixing such an \(e\) before letting \(n\) tend to infinity absorbs even the factor \(O_e(n)\) in the rank term.

### Products, fractions and omitted zeros

Within diagonal blocks the common repetition and enlarged identity blocks preserve triangularity across blocks.
The block additions give \(AB\) in the indicated order, and any extra identity summand can be absorbed into the stabilization in the definition of \(\mathcal T\).
The stable commutator identity of C748 applies over either ring.
Moving the negative terms of the class relation to the left gives (10) with both auxiliary matrices over \(R\).

Regularity of each denominator follows from finite support, even with torsion elsewhere in \(N\).
The coset factors associate because conjugation by \(N\) acts trivially on the localized coefficients.
For a common left denominator \(t\) of the entries of \(E_i s_{i+1}^{-1}\), left multiplication by \(s_{i+1}t\) clears the entries and gives diagonal \(t\).
This uses commutation among denominators only.
The adjacent \(s_{i+1}^{-1}s_{i+1}\) cancel in order, and for an empty product \(s_1=1\).
The extra positions needed to lift the repeated \(A\) with logarithm zero can carry the identity in the lift of the scalar multiplier.
Bounded multiplicativity thus leaves just the positive multiple of \(\mathcal L(X)\).

For rectangular \(D\), the orthogonal kernel summand of \(H+E\) carries the identity.
The fixed denominator \(m\) suffices for every power, and its residue has finite order in the scalar group.
The complementary summand contributes \(2n\mathcal P(D)\) in addition to its scalar weight, with total scalar term \(d\log m\).
The lower bound excludes a divergent negative integral and gives the claimed sign without using an inverse on that summand.

### Incidence examples and evidence

Restriction of scalars gives \(w=am\) and \(l=an\) in the notation of the examples, with \(l>w\).
At the construction prime \(q\), the integral product \(UV\) has rank at most \(w\) and reduces to the diagonal of infinite-order differences in the original groups, contradicting C1097 (5) under hypothesis (1).
For the block matrix itself, at \(p\ne q\) elimination gives \(qI_w\) and \(-q^{-1}\bar Y\).
The same elimination over the rationals gives \((w-l)\log q+\mathcal L(Y)\).
The infinite cyclic values have logarithmic mean zero.
In the finite cases of C756 the two lists of values are \(1-cd,1\) and \(q,1-\omega\) for nontrivial \(q\)-th roots \(\omega\), respectively.
They are nonzero and the indicated summed logarithms are strictly negative.
Invertibility of the rational multiplication matrix gives an inverse in the rational cyclic algebra.
Avoiding its finitely many denominator primes and \(q\) makes the reduction a unit of a finite ring, so its class has finite order.

I checked the bounded determinant arguments in FK52-U001 and HS07-U001 with the indicated rescaling to summed traces, including zero determinants.
I compared the cited project passages with [R1053](Yin_R_A1053_v1.md#finding), [R1054](Yin_R_A1054_v1.md#finding), [R699](Yin_R_A0699_v1.md#finding), [R533](Yin_R_A0533_v1.md#finding) and [R710](Yin_R_A0710_v1.md#finding).
For the underlying incidence constructions I used [R704](Yin_R_A0704_v1.md#finding), [R705](Yin_R_A0705_v1.md#finding), [R706](Yin_R_A0706_v1.md#finding), [R707](Yin_R_A0707_v1.md#finding) and [R708](Yin_R_A0708_v1.md#finding).
Restoring each initial selector and excluding later decisions in memory reproduced all nine recorded proposal hashes.
I did not re-audit the general external determinant proofs or the geometry of the groups.

I visually checked the coefficient classes, Theorem 2.7 and its proof in the 30-page BEK99 author copy.
The attribution of the counting method is accurate.
In that copy the displayed product bound on p. 20 at \(k=1\) gives \(n+1\), although the [binary class on pp. 3–4](../../literature/pdf/BEK99.pdf#page=3) gives \(n+2\) possible values of \(P(1)\), from zero through \(n+1\).
The local count in C1100 includes zero and does not rely on that bound.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1100_v1.md#statement) | All quantifiers, parts 1–3, closure assertions and incidence examples. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1100_v1.md#argument) | Whole proof, including (3)–(10), the order of limits, the kernel summand and both kinds of cyclic labels. |
| [Finding](#finding) | [C1096](../../claims/Yin_C_A1096_v1.md#decision-reviewed-moment-threshold) | Change of modulus on all powers, tail bounds, product moments and the right limit and derivative at zero. |
| [Finding](#finding) | [FK52](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Bounded multiplicativity with finite tracial normalization and zero determinants. |
| [Finding](#finding) | [HS07](../literature/HS07/Yin_U001.md#block-trace-weights) | Triangular blocks and shears with summed trace. |
| [Finding](#finding) | [C753](../../claims/Yin_C_A0753_v1.md#the-integral-logarithm) | Infinite cyclic law, chord integral, scalar restriction and integral block (10). |
| [Finding](#finding) | [C748](../../claims/Yin_C_A0748_v1.md#lifting-a-matrix-after-stabilization) | Stable commutator identity and elementary factors over unital rings. |
| [Finding](#finding) | [C754](../../claims/Yin_C_A0754_v1.md#the-matrix-tests-for-any-such-system-of-lines) | Omitted words, order of factors and dimensions of the punctured complex test. |
| [Finding](#finding) | [C755](../../claims/Yin_C_A0755_v1.md#decision-reviewed-hyperbolic-examples) | Infinite-order diagonal and negative block on the original group in (1). |
| [Finding](#finding) | [C756](../../claims/Yin_C_A0756_v1.md#decision-reviewed-cyclic-separation) | Common generator and the negative matrices of (3)–(5) at the specified orders. |
| [Finding](#finding) | [C1097](../../claims/Yin_C_A1097_v1.md#decision-reviewed-identity-congruence) | Trace conventions, rank test (5), expansion (6) and comparison with the rational inverse test. |
| [Finding](#finding) | [Borwein, Erdélyi and Kós](../../literature/pdf/BEK99.pdf#page=20) | Attribution of the list count in the proof of Theorem 2.7, with the local estimate checked separately. |
| [Finding](#finding) | [C587](../../claims/Yin_C_A0587_v1.md#clearing-conjugates-without-a-logarithmic-loss) | Clearing translated denominators by a product with zero logarithm. |
| [Finding](#finding) | [C758](../../claims/Yin_C_A0758_v1.md#the-field-and-the-localization) | Left and right clearing in a split extension as comparison for the nonsplit case. |

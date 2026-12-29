---
author: Yin
---

# Independent review of the fixed coefficient and the three range alternatives

## Finding

At 2026-12-29T05:33 UTC I found the full [C2257 v1 statement](../../claims/Yin_C_A2257_v1.md#statement) and [argument](../../claims/Yin_C_A2257_v1.md#argument) mathematically correct.
I reviewed them for Yin in an isolated agent context with no part in developing the proof.
I formed my first findings from the proposal at Git blob `602bdf11e778432f07aeb4035592fa58d779b191`, its fixed mathematical inputs and the free projection law, without proposer discussion or prior review reports.
I then compared the relevant findings of [R2221](Yin_R_A2221_v1.md#finding) and [R1653](Yin_R_A1653_v1.md#finding) with the dependency interfaces.
I also checked the subsequent attribution to Douglas at blob `4e1ecb8128c57efd9d60422559123f06a062b3f4`.
Removing just the two attribution sentences recovers the first blob.
This finding covers both readings of C2257 v1 and makes no Task completion assessment.

### Fixed columns and ranks

The dyadic basis in C1693 gives normalized matrix freeness for the whole conjugated von Neumann algebra, including the spectral projections of \(A\).
Pairing the two middle diagonal lists and applying the free substitutions of C2254 v2 preserves the joint trace with \(G\).
R1653 covers the dyadic calculation and R2221 covers these substitutions and the corrected signs.
Removing the later assessment and restoring the initial selector in C2254 v2 recovers R2221's reviewed blob `30930bc12ad2c82111007de4c6922ab91b41a9c9`.
In particular the inputs allow either marked word and any ordered selection of the other \(j\) columns, even for complex coefficients.
The tensor coefficient in (2) uses \(R_{l+1}\otimes B_l\), with the extra \(Q\) on the first factor.
The minus sign in (1) gives
\[
  \frac{\mu}{m^2}p_l b_l\le u_l\le p_l b_l .
\]
All products for a fixed time have finite support.
For \(\mu>0\), C2254 v2 (5) bounds even a varying state evaluation between \((4-2\sqrt3)\mu^3 u_l/m^4\) and \(4m^2 u_l/\mu\).
These bounds apply also to the regular lower bound and absolute coefficient sum, giving a positive lower limit in the interior case.

I checked the full normalized law in Collins and Kemp (1.6) and its endpoints against CK14 U001.
The masses at zero and one are \(1-\min(a,b)\) and \((a+b-1)_+\), respectively.
The free moments determine this compactly supported law, and faithfulness identifies its support with the spectrum.
Thus the positive mass for \(E_k\pi E_k\) in summed trace is \(m\min(k/m,r/m)\).
Equality of kernels transfers this rank to \(A_k\).
For \(r>k\) the cutoff of larger trace than \(k\) leaves no kernel in the corner and has strictly positive lower endpoint there.
The cutoff level times that endpoint bounds \(A_k\) below, so \(\|Q\|<1\) for \(r>N\).
For the full block \(k=m\) and for the zero support the ranks follow directly.

C2254 v2 (10) uses the normalized block trace, giving \(p_\infty=(1-r/N)_+\).
The corrected sign bound gives \(a_l\ge\mu p_l/m\), proving (5), and the coefficient norm bound gives \(a_l\le\|Q\|^{l+1}\).
Bounded trace-square approximation preserves the alternating centered moment identities for the support of \(Z^*Z\).
Its compression to the marked coordinate has norm equal to the optimal squared projection ratio on the closure of the range of \(Z^*\).
Density and continuity preserve this optimum for finitely supported test vectors.
For \(N>1\) and \(0<r<j\), inserting \(r/N,1/N\) into the upper endpoint gives (6).
At \(r=j\) that endpoint reaches one, and for \(j<r<N\) there is mass at one.
Full or zero support gives the asserted trivial cases.

### Optimal lift and series

For \(r<j\), rearranging the order inequality gives \(C=w/(1-w)\).
The displayed square for \(1-w\) decreases up to \(N-2\) when the positive interval exists.
At \(N-2\) its reciprocal is \((\sqrt{2(N-1)}+\sqrt{N-2})^2<6N\), as required in (7).
The factor construction gives \(\|h\|^2\le C\) and \(Yh=x\) forces the reverse bound by optimality.
Right translations preserve the closure of the range of \(Y^*\) and its orthogonal complement, so the extension has the required equivariance.
As the image of \(h\) lies in the support of \(Y^*Y\), the telescoping sums increase strongly to \(h^*h\).
Testing quadratic forms gives the asserted supremum of norms without needing norm convergence.

The rank gain \(\min(r,N)-\min(r,j)\) is positive exactly when projecting \(x\) on \(\ker Y^*\) gives a nonzero operator.
Faithfulness gives the same test for \(b_\infty>0\).
The decreasing powers converge strongly, so the individual coefficients have limits, and \(v_l\ge b_l/m\).
For \(j>0\), C2254 v2 (9), (12)–(14) use \(u=jd/m\) and \(y=td/(1-d)\).
Dividing by \(1-z=zt\) gives both series in (8).
Nonnegativity permits passage to \(z\uparrow1\), where \(m-jd\ge m-j>0\).
At \(r<j\) substitution gives \(\sum b_l=r/(j-r)\) and (4), while \(d\uparrow1\) forces both sums to diverge for \(r\ge j\).
For \(j=0\) the formulas requiring division by \(j\) are unused and \(B_l=x^*x\) at every time.

### Both critical ranks

At \(r=k>0\) the projection traces agree at \(k/m\le1/4\).
The full zero atom accounts precisely for the discarded complement of the corner.
The remaining density is comparable to \(s^{-1/2}\) near zero, giving finite logarithmic integral and infinite inverse trace.
At \(r=j>0\) the mass below \(t\) bounds \(1-d\) below by a positive multiple of \(\sqrt t\).
Hence the first series in (8) is integrable near one and nonnegative termwise integration gives the finite harmonic sum for \(b_l\).

At \(r=N\) both positive masses in the first comparison of (9) equal \(N\).
Projection of the high spectral subspace of \(A_N\) into that of \(A\) is injective by the strict quadratic form bound.
For the second comparison the high subspace of \(C_N\) has dimension \(N-F_{C_N}(s)\).
The additional orthogonality costs at most \(F_A(s)\) by polar decomposition, with the kernel of \(A\) already removed by \(\pi\).
The resulting strict bound above \(s^2\) gives exactly the second inequality of (9).
Integration with \(ds/s\) counts the negative logarithm on positive spectrum, with a factor \(1/2\) on the left for the argument \(s^2\).
The finite integral for \(C_N\) therefore gives the stated equivalence.
Regularized inverse order transfers the infinite inverse trace to \(A_N\).
In the normalized block trace, summing the powers gives (10) since \(-\log s/(1-s)\) is bounded near one and comparable to \(-\log s\) near zero.

### Range and quantifiers

For \(r<j\) the second block lift and the bounded partial sums follow from \(Yh=x\) and \(R_l\le I\).
For \(r>N\) the inverse of \(Z^*Z\) supplies the first block lift and geometric decay bounds the partial sums.
If \(r=0\), faithfulness forces \(T=0\), so \(V\), the coefficients in (1) and the Laplacians vanish even for \(j=0\).
The commuting scalar comparison \(s+t-st\le s+t\le2(s+t-st)\) on the unit square verifies both bounds for \(FF^*\).
Thus the limiting projection of the powers is onto \(\ker F^*\), with squared distance \(\lim p_l b_l\) positive precisely for \(j<r<N\).
For an actual solution the upper comparison telescopes to the uniform bound \(2\|\xi\|^2\) on the partial sums of \(p_l b_l\).
At the lower positive endpoint \(p_\infty>0\) and \(\sum b_l=\infty\), while at the upper endpoint \(b_\infty>0\) and \(\sum p_l=\infty\).
At both endpoints the product tends to zero, proving approximate solvability without a square-summable solution.
The harmonic tests above give (3) in each row.
Since \(0\le r\le n\le m/4\), the list covers every possible fractional rank in an open interval and every positive integral rank as an upper endpoint.
At zero the positive spectral integral vanishes.

### Source coverage

I accepted the free projection law after checking (1.6) and its endpoints on pages 3–4 of the retained arXiv v3 edition, without auditing its original derivation.
The initial text proved the bounded factorization locally but omitted its attribution.
I checked the added reference against Douglas, Theorem 1 and the proof from (2) to (3) on printed pages 413–414.
The source treats bounded operators on one Hilbert space.
The local argument gives the rectangular version at \(\lambda^2=C\) and verifies equivariance separately.
I found no remaining source gap at the checked scope.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2257 v1 statement](../../claims/Yin_C_A2257_v1.md#statement) | All input choices, (1)–(7), the three range cases, state tests, optimal constants and simultaneous rank and logarithm test. |
| [Finding](#finding) | [C2257 v1 argument](../../claims/Yin_C_A2257_v1.md#argument) | Whole proof including both spectral counting inequalities, (8)–(10), the lift and the distance and range tests. |
| [Finding](#finding) | [C2254 v2 decision](../../claims/Yin_C_A2254_v2.md#decision-reviewed-two-translations) | Selected walks, marked words and corrected estimates (3)–(5) for every finite time. |
| [Finding](#finding) | [C2254 v2 trace identities](../../claims/Yin_C_A2254_v2.md#two-trace-identities) | Complementary trace and parameter conventions in (9). |
| [Finding](#finding) | [C2254 v2 block argument](../../claims/Yin_C_A2254_v2.md#from-a-block-trace-to-the-marked-column) | Freeness and normalized diagonal trace in (10), and the signed marked coefficient in (12). |
| [Finding](#finding) | [C2254 v2 series](../../claims/Yin_C_A2254_v2.md#positivity-at-each-step) | Resolvent expansions (13)–(14), including the empty block. |
| [Finding](#finding) | [C1693 v1 decision](../../claims/Yin_C_A1693_v1.md#decision-reviewed-free-basis) | Full algebra freeness for the dyadic change of basis and all input spectral projections. |
| [Finding](#finding) | [R2221](Yin_R_A2221_v1.md#finding) | Independent coverage of the v2 substitutions, sign correction, compressed traces, series and uniform estimates. |
| [Finding](#finding) | [R1653](Yin_R_A1653_v1.md#finding) | Independent coverage of the dyadic construction and full matrix freeness. |
| [Finding](#finding) | [CK14 U001](../literature/CK14/Yin_U001.md#ck14-u001) | Projection probabilities, atoms and support endpoints. |
| [Finding](#finding) | [CK14 (1.6)](../../literature/pdf/CK14--arxiv-v3.pdf#page=3) | Full trace density, atoms and endpoint formula on pages 3–4, including equal traces. |
| [Finding](#finding) | [Douglas inspection](../literature/Dou66/readme.md) | Attribution and scope of bounded majorization and reduced factorization. |
| [Finding](#finding) | [Douglas Theorem 1](../../literature/pdf/Dou66--institutional.pdf#page=1) | Added attribution for the bounded factor construction on pages 413–414 and the scope of its local adaptation. |

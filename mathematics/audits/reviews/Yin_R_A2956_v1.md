---
author: Yin
---
# The single relation and power tests in C2965 v2

## Finding

At 2027-01-01T21:58 UTC an isolated agent for Yin independently checked the entire statement and argument of C2965 v2.
The reviewer took no part in development or repair and received the fixed mathematics, contract references and review instructions without prior findings on the proof.
I found no gap in the stated reductions or estimates.
I checked the cited results as inputs at the uses below, without undertaking a new proof audit of their full dependency chains or original literature.

### Quotients and realizations

In the full presentation of C2964 the new relation solves for the free generator \(g_1=s^jh_*^{-1}\), since \(s,h_*\) lie in \(P_*\).
The only changed edge label is then \(s^j\), of infinite order by the free even family in C413.
In each list, between consecutive vertex labels the cyclic exponent is the difference of two residues plus a multiple of \(M\).
Vanishing forces equal residues and no intervening pure power.
This would reverse the nonloop immediately, while at a loop it only joins a run of like powers of one infinite-order label.
Thus even coincident labels at different residues preserve freeness.
Amalgam normal form embeds both vertices, and the tree fixed point for any finite cyclic subgroup proves torsion-freeness.
The presentation stays finite, \(U\) embeds and two different exponents would force a nonzero power of \(s\) to vanish.

The two words at \(b_0,s^{-j}b_0s^j\) realize the recursive markings with repetitions by C413.
For an arbitrary two-marked torsion-free group, match successively longer finite test lists at increasing odd indices, then extract for all ambient words.
Eventual truth gives a normal kernel containing the initial relators and closed under positive roots.
Testing words in \(v_1,v_2\) identifies the embedded marked subgroup exactly.
In the single HNN extension of C1394 with trivial designated central subgroup, projection sends both associated lists to free lists regardless of identities or repetitions among the input labels.
Solving the stable-letter equations gives the displayed \(w_i\) of length \(O(i+1)\).
Appending generators after the prescribed labels therefore retains the whole finitely presented input, with finite presentation after products and this extension.
For general inputs the support subgroup suffices by right cosets.

### Coefficients and regular spectra

There are \(8k^2c\) formal positions, including canceling pairs.
After filling them, \(\|T\Lambda\|_1\le8c\).
The free adjacency bound and symmetry in C2955 put \(\Lambda\) in \([1/2,8]\) with \(\tau\log\Lambda\ge\tfrac12\log4\).
The product trace adds \(\operatorname{rk}(T)\tau\log\Lambda\) to the omitted logarithm, preserving nullity, divergence and bounded invertibility.

Before any relations the row counts in C560 give \(17\cdot5+5\cdot17=170\) as an upper bound for \(\|W\|_1\), hence \(\|S\|_1\le2^{16}\).
Since \(\varepsilon(S)=I_2\), we have \(\varepsilon(D)=I_{2k}\) and \(\varepsilon(E)=0\).
For \(L_0=k+8k^2c\), the two squares cost at most \(4L_0^2 2^{32}+4k2^{64}\), using the \(k\) diagonal copies in the second square.
Substituting the first \(8k^2c+2\) words preserves the budget and gives the claimed length since each expanded term uses a bounded number of labels.

On the realized direct product the kernel projection of \(S\) has trace one, so its summand contributes exactly the law of \(A^*A\) for \(A=T\Lambda\).
The complementary summand in C560 has zero kernel and logarithmic error bounded by \(80k\log(4(k+8c))\), now using the actual coefficient sum.
Adding twice the free factor contribution gives (1), including zero input and logarithm \(-\infty\).
Bounded invertibility in the reverse direction follows from the first summand since a bounded-below square matrix over a finite von Neumann algebra is invertible.
C560 supplies the forward direction.

### Free letter and ordinary matrices

Killing \(a,b\) kills both \(b_0\) and its conjugate for every \(Z\).
The factor \(V\) in \(V*\langle Z\rangle\) is killed in every tracial matrix ultraproduct by restriction, and a nonzero abelianization would give a nontrivial unitary character.
C2963 (4) thus applies with subgroup \(V\), comparison matrix \(I_{2k}\) and input trace of mass \(2k\).
Its factor two is absorbed in \(C_{k,c}\), uniformly in dimension, shift and \(Z\).
Exact unitary solutions kill \(V\) already in finite dimension.
Over fields, telescoping costs only the occurrences of \(a,b\) and their inverses, since invertible multipliers preserve rank.
Adding block ranks with divisor \(d\) and applying C2964 (2) gives the asserted characteristic dependence.
Both estimates precede power substitution, so their constants stay independent of \(j\).
At \(Z=s^j\) the entries on \(V\) and on the corresponding quotient arise from identical elements over the two embedded copies of \(U\), proving equality of regular laws.
The finite matrix estimates alone give no transfer to the regular representation.

### Lower bounds

For individual finiteness, (1) transfers injective Gram tests with no kernel change.
C1397 parts 1–2 at normal subgroup order one apply separately in each class, using the limit groups for general inputs and actual odd indices for finitely presented inputs.
The reverse implications follow by inclusion.

For uniformity, every injective input on \(U\) has infinitely many injective realizations, so the upper inequality in (1) gives \(2\mathcal P_U(T)\ge-D(k,c)-E_{k,c}\) even with an eventual bound.
The same holds for the test on pairs in \(V\) because each \(W_j\) embeds there.
Failure of the complex rectangular nullity assertion of A0004 v1 gives a noninteger rank.
C1396 at order one then gives an injective integral Gram matrix with divergent logarithm on a finitely presented torsion-free group.
Embedding that group in \(U\) contradicts this estimate.

I checked the hypothesis used in C1397 (2) directly against A0004 v1.
Finite marked patterns realized in \(U\) and upper semicontinuity of the omitted logarithm give equality of the unrestricted infima at fixed bounds, even at minus infinity.
Integrality is needed only on \(U\) to choose rows and columns increasing rank one at a time.
The resulting injective square submatrix has the same positive mass and no larger singular tails, hence no larger logarithmic integral.
Rank zero uses the scalar identity since \(k,c\ge1\).
Taking the maximum over the possible positive sizes gives (3), and specialization cannot increase the reverse budget \(F_{k,c}\).
These implications establish neither a lower bound unconditionally nor completion of either Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2965 v2 statement](../../claims/Yin_C_A2965_v2.md#statement) | All four parts, both group classes and both kinds of finite matrix comparison. |
| [Finding](#finding) | [C2965 v2 argument](../../claims/Yin_C_A2965_v2.md#argument) | Entire proof, constants, embeddings, limiting quantifiers and dependency uses. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Trace, omitted logarithm and torsion-free lower-bound questions. |
| [Finding](#finding) | [A0004 v1 contract](../../tasks/Yin_T_A0004_v1.md#contract) | Finitely presented torsion-free groups and complex rectangular matrices. |
| [Finding](#finding) | [C2964 v1](../../claims/Yin_C_A2964_v1.md#statement) | Presentation, universality and matrix obstructions. |
| [Finding](#finding) | [C2964 v1 lists](../../claims/Yin_C_A2964_v1.md#two-generators-with-a-fixed-input-pair) | Substitution in (4), freeness and vertex embeddings. |
| [Finding](#finding) | [C413 v1](../../claims/Yin_C_A0413_v1.md#two-elements-of-a-finitely-presented-group) | The universal group, prescribed odd pairs, density and repetitions. |
| [Finding](#finding) | [C1394 v1](../../claims/Yin_C_A1394_v1.md#pairs-of-generators-with-a-shared-center) | Single pair construction at trivial center with arbitrary finite lists. |
| [Finding](#finding) | [C2955 v1](../../claims/Yin_C_A2955_v1.md#fixing-the-signed-positions) | Free factor law, logarithm and padding. |
| [Finding](#finding) | [C560 v1](../../claims/Yin_C_A0560_v1.md#argument) | Triangle factor, row counts, reducing summands and estimates at \(t=2\). |
| [Finding](#finding) | [C2963 v1](../../claims/Yin_C_A2963_v1.md#word-matrices) | Shifted singular values with the free generator left unrestricted. |
| [Finding](#finding) | [C1397 v1](../../claims/Yin_C_A1397_v1.md#statement) | Individual Gram reduction at order one and uniform infimum identity (2). |
| [Finding](#finding) | [C1396 v1](../../claims/Yin_C_A1396_v1.md#statement) | Noninteger rank implication at order one, preserving finite presentation when given. |

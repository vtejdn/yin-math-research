---
author: Yin
---
# Uniform spectral gaps for the two lifted leg matrices

## Finding

At 2026-12-23T05:40 UTC I independently reviewed the complete [statement](../../claims/Yin_C_A1358_v1.md#statement) and [argument](../../claims/Yin_C_A1358_v1.md#argument) of C1358 v1 in the revision of 2026-12-23T05:36 UTC.
I was a separate reviewing agent for Yin and took no part in developing the proof.
I received the fixed claim and access to its inputs without a previous verdict, development discussion or author defense.
I formed the finding from those materials and used no earlier review to establish any step.
I find the proof valid for each allowed choice of \(S\), each fixed field basis and all the stated twists.

### Geometry and the leg estimate

I checked the signed coordinate projection and the leading coefficient argument of C755.
The coefficient of \(U^j\) in a putative cycle of \(j\le50\) successive line moves is a nonzero outer product times nonzero scalars, including in characteristic two.
Each multiplier \(I_2+cUN_t\) has determinant one, so a level retains complete lines and creates no short cycles.
The [count in C765](../../claims/Yin_C_A0765_v1.md#a-random-product-with-a-large-regular-part) follows by solving for the fourth matrix entry with invertible upper left entry, leaving \(150\) free coefficients.
Averaging gives the required density on at least one level.

I checked the 1999 edition of Bridson and Haefliger, [Theorem II.5.4 and Lemma II.5.6, pp. 206–207](../../literature/pdf/BH99.pdf#page=229).
The lifted complex is simply connected, two-dimensional and Euclidean with finitely many shapes.
Even shared endpoints of distinct hypotenuses cause no difficulty under [Definition I.7.37](../../literature/pdf/BH99.pdf#page=137), since the gluings identify faces by isometries and preserve their interiors injectively within each triangle.
The shortest apex circuits have length \(4(\pi/2)\), and a tip circuit uses more than \(100\) angles of \(\pi/4\).
The link test concerns injective loops and works also for disconnected tip links.
I accept the resulting \(\mathrm{CAT}(0)\) conclusion at the level of these statements and hypotheses.
The local cone and geodesic arguments also agree with [I.7.39](../../literature/pdf/BH99.pdf#page=138) and [II.1.4(2)](../../literature/pdf/BH99.pdf#page=183), since the stars have positive local radii and the curvature parameter is zero.
I did not re-audit the book's proofs.

With paths multiplied in traversal order, \(b^{-1}g_e=(g_e^{-1}b)^{-1}\) gives precisely the left translation used on each input fiber.
The comparison cosine is strictly positive even in a distance tie, so two discarded legs of one type at the same apex would have link distance less than \(\pi\), contradicting their distance \(\pi\).
At a tip the same strict inequality puts every two retained point directions two link edges apart.
Absence of four-cycles makes the joining line unique, and three different joining lines would give a six-cycle.
Thus each retained tuple extends by zero to a line, including the singleton case.
At the root all outgoing apex legs are retained or all incoming tip legs are discarded, as appropriate.
The two sums of squares count each input at least \(q-1\) times and at most once respectively.
This proves (1) by the reverse triangle inequality for either leg type, with arbitrary scalar phases, also after composing with a common output contraction.

### Coefficients and lifts

I checked the central presentation against C754, C756 and C765.
The omitted words in the free basis of C754 give an infinite cyclic summand after abelianization and identification of their classes by total coefficient.
Translation preserves that coefficient, so conjugation by the based paths leaves their common image fixed.
This detects infinite order of the central generator, also on the level via its map to the full extension.
Killing \(\zeta\) restores exactly the full face relations.

Both corrections use \(A^{-1}\) on the polynomial index, since the right factor uses the transpose over \(k\).
The resulting functions interpolate the identity on \(E\), and their products sum to zero on every complete line by \(2d(s-1)<q-1\).
The relation \(g_lg_xg_r^{-1}=\zeta^{-1}\) gives \(g_l^{-1}g_r=\zeta g_x\) at a mark.
Hence the only surviving term before \(J\) is \((\zeta-1)g_x\) in the permuted column, and right multiplication by \(-g_x^{-1}\) gives (3).
The corrected coefficients equal the original ones on the full grid construction because \(A=R\).
On one level interpolation only fixes their values at the marks.
Restriction of scalars respects products, and the signed integral permutation reduces correctly even at \(p=2\).
The rank argument concerns the lifts of the separate factors in (4).

### Probability and rank

Before conditioning, the full grid interpolation identities for \(1\) and the coordinates separate every pair of evaluation columns up to scalar, even on a single level.
Thus each pair of distinct evaluations is uniform on \(k^2\).
Within a multiplication block the coordinate forms along any fixed row or column are independent, by invertibility of multiplication by a nonzero field element.
These facts give \(\mathbb E X_j^*X_j=aI_{am}\) for both block orientations without requiring joint independence of all entries.
The projection removes the mean because the phase at each lifted tip is common to the entire input block.

In the eighth moment at most four independent row indices can survive, giving the stated probability bound after division by \(r^8\epsilon^8\).
The union in (6) covers both orientations and the two arrays of entries in each.
The subtracted Gram matrix of the row mean costs at most \(\epsilon^2\) per entry, so the loss on a line is at most \(aq(\epsilon+\epsilon^2)<1/4\).
For the global estimate, scalar convexity in the eigenbasis of \(H+tY\) bounds the second derivative integrand by \(\operatorname{Tr}(Y^2e^{H+tY})\).
Since \(Y^2\le Y\), integrating \(f''\le f'\) gives the claimed one-step bound without a commutation assumption.
The conditional expectation uses independent rows and \(\mathbb E Y_j=I/(3am)\), yielding the tail \(e(am)^{-2}\) and the factor \(9am\log(am)/r\) in (8).
I checked \(s\ge q/801\), the strict numerical comparison at \(32\cdot1600^{200}\), and monotonicity of \(q/(\log q)^2\) above it.
With \(r\ge m/q\) and \(m\ge q^{150}\), (6) is at most \(4\cdot1024^8q^{-278}\).
The total failure probability divided by \(1-1/(q-1)\) stays below one and tends to zero, which justifies conditioning without preserving row independence.

The good event depends solely on the coefficients.
The adjoint on the right legs changes translations to inverse translations up to phase, so the positive bound from (1), (7) and (8) holds simultaneously for all the twists.
Invertibility modulo \(p\) gives nonzero integer determinants for the lifted constant corrections, and \(J_{\mathbb Z}\) is unitary.
The section cocycle gives precisely the permitted phases, including every \(w\) with \(w^l=1\) in the cyclic quotient.
The adjoint lower bound makes \(\mathcal D_1\) onto and bounds it below off its kernel by polar decomposition.
The lower bound for \(\mathcal B\) ensures that the product has this same kernel and that its range is closed, with projection equivalent to \(I_{am}\).
This proves the product gap and the rank \(am\) for the summed trace.

The cited geometric and algebraic inputs apply at the scopes below.
The matrix concentration argument is proved locally and requires no imported tail estimate.
I did not check a separate literature attribution for the related matrix Chernoff bound.
The review leaves the direct entrywise lift and the correction term outside its rank conclusion and makes no Task completion assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1358_v1.md#statement) | Both point sets, both leg estimates, the modular product and the simultaneous rank and gap assertions for the specified integral factors. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1358_v1.md#argument) | Entire proof through the cyclic quotients, including geometry, coefficient laws, both concentration estimates, conditioning and polar decomposition. |
| [Finding](#finding) | [C753](../../claims/Yin_C_A0753_v1.md#decision-reviewed-stable-counterexample) | Interpolation, marked entries and the signed column operation. |
| [Finding](#finding) | [C754](../../claims/Yin_C_A0754_v1.md#decision-reviewed-free-kernel) | Based paths, omitted words, full triangle presentation and the higher-dimensional interpolation calculation. |
| [Finding](#finding) | [C755](../../claims/Yin_C_A0755_v1.md#decision-reviewed-hyperbolic-examples) | Parameters, affine coordinates, lines, girth and incidence description of the full links. |
| [Finding](#finding) | [C756](../../claims/Yin_C_A0756_v1.md#decision-reviewed-cyclic-separation) | Infinite cyclic kernel, face signs, original factors and central quotients. |
| [Finding](#finding) | [C765](../../claims/Yin_C_A0765_v1.md#decision-reviewed-determinant-levels) | Level size, intact lines, marked density and central presentation on the level. |
| [Finding](#finding) | [BH99](../literature/BH99/readme.md#yin) | Statement and application of II.5.4 and II.5.6 in the finite-shape Euclidean universal cover. |

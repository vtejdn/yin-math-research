---
author: Yin
---

# Independent review of modular factorizations with a fixed number of columns

## Finding

At 2026-12-14T06:07 UTC I independently reviewed for Yin the entire [C564 v1 candidate](../../claims/Yin_C_A0564_v1.md#decision-initial) dated 2026-12-14T06:01 UTC.
Its unfiltered Git blob hash was `1ddf6c7f24cb3da15dd5e0d48b985959c377cd3a`.
I worked in a separate agent context and took no part in developing the proof.
I received the locator, hash and review scope without development dialogue, author defenses or prior findings on the candidate.
I formed my initial finding from the candidate, the A0006 v2 contract and the mathematical inputs before consulting R508 for format and the supporting project reviews.
I then compared the source passages below with the recorded uses.

The proof establishes (2) and (3), the matching and rectangle bounds under the stated cycle exclusions, and the rational factorization (7) with the claimed support and exponent.
The determinant criterion allows both row counts to grow.
The cycle restrictions concern the combined supports after collecting labels and do not establish the existence of a family with the required rank increase.

### Rank and logarithms

The lift vanishes off the modular support because the only multiple of \(q\) in the allowed interval is zero.
Its coefficient norm is at most \(mq/2\), giving the bound \(D\) on the integral stack and \(D^2\) on its Gram matrix.
On \(\ker V\) the second block is \(Y/q\), so the stack and \(A\) have exactly the same kernel.
The orthogonal difference \(\ker V\ominus\ker A\) has trace dimension \(\delta\) and lies in the positive spectral support of \(|T|\).
Every nonzero vector there has norm ratio at most \(S/q\) under \(T\), whereas a vector supported strictly above \(S/q\) has larger ratio.
The projection for \((0,S/q]\) is therefore injective on the difference, and polar decomposition gives it trace at least \(\delta\).
Since \(S/q\le D\), charging \(\delta\) of the positive mass at \(S/q\) and the remaining \(r\) at \(D\) bounds the integral of \(2\log t\) from above, also for an infinite negative part.

In (3) the last \(a\) coordinates are invariant for the lower triangular shear.
Both diagonal corners are identities, so HS07 gives determinant one.
The diagonal scaling contributes \(-(a/d)\log q\) with the normalized trace.
Injectivity removes every zero atom, and FK52 allows zero ordinary determinant even then.
Restoring the summed trace gives (3) without subtracting two infinite logarithms.
For fixed \(d\) and \(\inf\delta>0\), (2) is eventually at most a negative constant times \(\log q\), while \(0<\log(2+\|B\|_{\ell^1})\le\log(2+D^2)=o(\log q)\).
Right cosets give copies of the original action with the group trace read at the identity coset, and a finite-order element of the restricted direct product has finite order in every coordinate.

### Residues and the two weighted counts

At each update every inactive term stays inactive, and the selected factor \(1+h_{ij}\) drops by a fraction at least \((1-c)/2\).
Taking logarithms of the product gives \(n\le16ab^3\log(1+m)\), including \(n=0\) for empty support.
The nonzero integer \(u\) need never be inverted modulo \(q\).
For fixed \(i,v,z\), each right term determines at most one left term, so bounding the inactive coefficients and \(u\) by \((4S)^n\) gives \(|Z_{iv}(z)|\le S(4S)^n<q\).
This proves vanishing at \(K_{iv}=0\) and excludes a singleton active incidence satisfying (8).
At termination (8) holds for more than a fraction \(c\) in every nonempty active class for each right term.
Incidences with zero product coefficient modulo \(q\) remain in the count.

At a product of multiplicity \(l\ge2\) the ordered weights sum to \(l\).
On each side a pair of terms occurs at most once by the four-cycle exclusion.
The resulting quadratic form has zero diagonal and is affine under redistribution between nonadjacent terms.
If six-cycles are also excluded, every clique of at least two terms lies at one product, since a third term meeting a pair elsewhere would force a four-cycle or a six-cycle.
For clique size \(k\) between two and \(l\), the coefficient bound is \((1-1/k)/(l-1)\le1/l\le1/2\).
This proves (9) with ordered pairs and gives the asserted improvement on both sides.

Removing zero weights drops whole product vertices, and every class still occurring has \(p_js_j>0\).
For each retained pair the two factors in Cauchy–Schwarz multiply to \(\lambda_i\mu_v\).
The row estimate uses \((\sum_j h_{ij}\xi_j)^2\le(\sum_j h_{ij}s_j)(\sum_j h_{ij}/p_j)\).
Summing after the row bound leaves \(R\sum_j p_j/p_j=Rb'\), with \(Cb'\) on the column side.
Thus (4) has factor \(\kappa\), and the empty case has both sides zero.

In C442 a positive perfect matching bounds the scaling objective below and the quadratic regularization forces the marginal errors to zero.
Only the array is copied for the rectangular application.
Summing the positive scaling factors over the copies gives marginals tending to \(s,l\) on the original array, where (4) still uses precisely the original \(b'\) classes.
Since \(c\ge7/8\), one has \(b^2(c^{-2}-1)=(1+c)/(8c^2)\le16/49<1/2\).
The fractional part of \((\kappa b')^2\) is either zero or \(1/4\), so the integer area cannot exceed this square.
The same calculation for the squared matching size gives the bound \(\kappa b\).

The cover from C512 splits \(Z\) into the covered rows and a remaining part supported on the covered columns.
The trace dimensions of their ranges are at most the respective cover counts, with no countability or quotient assumption needed here.
On \(\ker V\) one has \(Z=uY\), giving \(\delta\le\operatorname{rk} Z\).
An individual rank increase forces the corresponding row of \(Z\) to be nonzero, hence an active class in that row.
If each row increases rank individually and every entry of \(V\) is nonzero, this makes the entire rectangle positive.
For \(a=b=1,d=2\), a zero column of \(V\) would also vanish in \(Y\) for \(q>S\).
Otherwise rank two would require a positive rectangle of area two, impossible above the threshold, whose logarithm is \(O(\log(2+m)\log S)\).

### Excluding eight-cycles on one side

Fix one row and a nonempty remaining set after removing the classes whose row in \(V\) is zero.
Choose \(j\) maximizing \(u_jv_j\) when all positive \(u_j\) exceed \(H\).
At each equation with multiple remaining incidences, pairing within the maximizing class and pairing a lone member with another class when needed covers at least half the incidences of that class.
Counting both orientations within the class gives (10) if at least half its incidences occur at such equations.
The column count uses distinct copies of a right term at different columns.
From \(u_jv_j/(4b)\le v_jv_k\) and \(u_kv_k\le u_jv_j\) one obtains \(v_k\ge u_j/(4b)\) and \(v_j\ge u_k/(4b)\).
Since \(u_j,u_k>H\), all four counts exceed \((64b^2)^2\).

Each selected undirected edge has a unique product.
In a four-cycle of the graph on terms, adjacent edges would use distinct products by disjointness of the pairing there.
Equal products on opposite edges would share the two terms of an intervening edge with its product, violating the original four-cycle exclusion.
Four distinct products would form an eight-cycle.
Thus on the side with no eight-cycles the ordered adjacency matrix between the two classes contains no all-one two-by-two submatrix.
This also holds for \(j=k\), since a zero diagonal forces the two predecessors and the two common neighbors to be four distinct vertices.
The degree count gives \(e/(ww')\le1/w'+1/\sqrt w<1/(16b^2)\).
Multiplying by the other side's elementary bound contradicts \(e^2\ge(u_jv_j)^2/(16b^2)\).
No exclusion of six-cycles enters this argument.

### Denominators, parameters and simultaneous primes

Averaging now selects one right term whose singleton equations remove more than half of one class.
Cancellation in the group gives distinct equations, all with the same nonzero integer coefficient \(\beta\).
The sum of absolute coefficients per equation includes the right side and is bounded by \(S\).
Multiplying the old forms and denominator by \(\beta\) and using the old forms in each new equation therefore costs at most a factor \(S\) per step in (11), independently of the number removed.
Each class contributes parameters at most once and can be more than halved at most \(\lceil\log_2(1+m)\rceil\) times.
The final substitution into every original equation gives row norms at most \(S^{L+1}\) and preserves modular consistency even for nonunit \(\beta\).

If the coefficient rank is \(p\), an inconsistent rational system has a nonzero augmented minor of order \(p+1\).
Expanding its last column modulo \(q\) gives only coefficient minors vanishing integrally or repeated columns.
This forces divisibility by \(q\) for arbitrary composite moduli as well, even with no parameters.
The product of row norms is at most \(S^{(P+1)(L+1)}\), so the strict threshold precludes inconsistency.
Division by the final nonzero denominator over \(\mathbb Q\) solves all equations on the prescribed support.
This proves (7) row by row with no factor for the number of rows and gives equality of the two kernels.
Since \(P=16384b^6\) and \(L+1=O(b\log(2+m))\), a positive rank increase forces \(N/2\le\log q\le(P+1)(L+1)\log S=O(b^7\log^2 N)\) in the stated polynomial regime.

For common integral \(V,Y\), the Chinese remainder theorem applies coefficientwise on the union of the left supports.
The central binomial estimate of C480 gives \(\log q\ge N\log2-\log(N+1)-\sqrt N\log N\ge N/2\) for large even \(N\).
Thus polynomial bounds give the required small logarithm of \(D\).
For \(Y=I_d\) the stack is injective and the increase is \(d-r\).
The test for general \(Y\) needs only its restriction to \(\ker V\).

### Sources and limits

I verified the cited project arguments at the interfaces below and compared them with the indicated independent findings.
The bounded determinant calculation uses the traced derivative and the positive approximation from above in FK52, which work with a faithful normal tracial state as in the retained adaptation.
I checked those passages and the invariant corner formula of HS07 in the cited editions.
I also checked the mass transfer in MS65 and the covering theorem in Paf10, the latter now cited in C512 after the attribution question in R455.

Theorem 1 on page 1 of Ver18 gives exactly \(w+\sqrt w\,w'\) for \(m=w,n=w',s=t=2\).
The right inequality in the source proof's binomial comparison is reversed in print and should read \(\binom xt\le x^t/t!\) for \(x\ge t-1\).
The degree calculation in C564 proves the required case directly and avoids this misprint.
I found no unresolved source issue affecting these uses.
I did not audit the remaining source results, test a construction by computation, assess priority or review completion of A0006.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0564_v1.md#decision-initial) | The open decision of 2026-12-14T06:01 UTC and the selected inputs at their actual uses. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0564_v1.md#statement) | Fixed-column criterion, matching and rectangle estimates, rational lifting and all hypotheses and thresholds. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0564_v1.md#argument) | Whole argument (1)–(11), including singular values, both cycle counts, composite moduli, exponents and simultaneous primes. |
| [Finding](#finding) | [FK52](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Published pp. 521–524 and 528–529, ordinary bounded multiplicativity and its finite tracial adaptation in (3). |
| [Finding](#finding) | [HS07](../literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Author edition pp. 22–23, Proposition 2.24 and (2.60)–(2.62) for the shear. |
| [Finding](#finding) | [C442](../../claims/Yin_C_A0442_v1.md#approximate-diagonal-scaling) | Positive perfect matching and approximate marginals as in [R384](Yin_R_A0384_v1.md#rectangles). |
| [Finding](#finding) | [C442 quadratic estimate](../../claims/Yin_C_A0442_v1.md#a-quadratic-inequality-on-the-blocks-of-a-row) | Redistribution and the [reciprocal weights](../../claims/Yin_C_A0442_v1.md#coupling-the-two-inequalities) adapted for (9) and (4). |
| [Finding](#finding) | [C512](../../claims/Yin_C_A0512_v1.md#two-finite-matching-facts) | Finite cover and upper rank bound alone as in [R455](Yin_R_A0455_v1.md#finding). |
| [Finding](#finding) | [C480](../../claims/Yin_C_A0480_v1.md#the-same-target-at-many-primes) | Prime power count in the central binomial coefficient as in [R422](Yin_R_A0422_v1.md#torsion-free-polynomial-loss). |
| [Finding](#finding) | [L102 inverse criterion](../../ledger/Yin_L_A0102_v1.md#what-would-give-a-fixed-size-estimate) | Comparison with the square identity target and its unproved simultaneous premise. |
| [Finding](#finding) | [L102 count](../../ledger/Yin_L_A0102_v1.md#a-common-right-factor-for-the-marked-line-blocks) | Ordered pair weights for repeated lists with a single surviving label. |
| [Finding](#finding) | [C479](../../claims/Yin_C_A0479_v1.md#the-group-and-the-line-matrices) | Individual tip links as in [R421](Yin_R_A0421_v1.md#modular-factorizations), before combining supports. |
| [Finding](#finding) | [C506](../../claims/Yin_C_A0506_v1.md#statement) | Comparison with stable integral elimination under augmentation as in [R449](Yin_R_A0449_v1.md#finding). |
| [Finding](#finding) | [MS65](../../literature/pdf/MS65.pdf#page=1) | Theorem 1, pp. 533–534, transfer at nonadjacent vertices for the unweighted graph. |
| [Finding](#finding) | [Paf10](../../literature/pdf/Paf10.pdf#page=106) | Theorem 11.2, p. 11–2 of the 19 February 2013 version, finite bipartite matching and vertex cover. |
| [Finding](#finding) | [Ver18](../../literature/pdf/Ver18.pdf#page=1) | Theorem 1 with both forbidden side sizes two, attribution for the bound proved after (10). |
| [Finding](#finding) | [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) | Omitted-zero convention, summed trace, norm and limits of the fixed-size criterion. |

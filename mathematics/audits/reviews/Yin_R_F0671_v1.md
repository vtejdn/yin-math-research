---
author: Yin
---

# Independent review of the determinant bound with two perturbation scales

## Finding

On 2026-12-26T20:49 UTC an isolated agent for Yin reviewed the complete statement and argument of [the candidate of 2026-12-26T20:46](../../claims/Yin_C_F0667_v1.md#decision-mixed-candidate).
The reviewer had no part in proof development and received the fixed candidate, the applicable rules and the dependency and Task scopes below.
The reviewer checked the argument directly without access to development discussion, author defenses or prior review findings.

**Verdict.** The proof establishes (5) for every fixed rank bound, uniformly in the orbit weights, including zero.
Both methods of proving positive test norm work under their respective hypotheses.
I found no mathematical gap requiring repair.

### Mixed derivatives

The identity \(X[B][C]=X[B+C]\) follows by multiplying out the two inverse factors and works for singular \(X\).
It identifies the coefficients of square-free monomials with the required mixed derivatives, even for repeated directions.
At order \(j+1\ge2\) there is a fully restricted insertion to remove.
In its unweighted derivative, each scalar evaluation contributes at most \(2\sum_a m_a\) products of linear forms in the two fresh variables, with coefficients depending on the shared probes.
Consequently the minor sizes and degrees are bounded before selecting any matrix, subspace or weight.
The recursion for these minors always lowers the order, so its union through \(N=b\sum_a m_a\) is finite.

At maximum initial rank \(r\), each minor form of order \(1\) through \(r\) has positive norm because its row and column arguments can be chosen independently.
One can test them together with the desired coefficient using the same probes throughout.
In each variable the span of the separate maximizing components has dimension at most the number of polynomials.
On these smaller balls compactness of the normalized tuples and nonvanishing of the product of nonzero polynomials give a uniform simultaneous fraction of the maxima.
This also applies to the later trace product, with zero factors handled separately.

The order \(r+1\) minor has zero constant term for every choice of arguments.
Every nonempty subset of the remaining \(j\) insertions is allowed, so the lower orders for this zero-norm form kill every other coefficient in the quotient ring.
This covers \(r=0\) and removes the last residual in elimination for \(r>0\) without assuming constant rank near \(X\).
At pivot \(i\) the two cross entries after the earlier eliminations are \(d_i[u]/d_{i-1}\) and \(d_i[w]/d_{i-1}\).
Their product divided by \(d_i/d_{i-1}\) is the stated \(\lambda_i P_i Q_i\).
All replacements and cofactors are evaluations of the corresponding minor forms.
Normalizing by the chosen constant terms and inverting by the finite geometric series therefore controls the ratios even for arbitrarily small nonzero minors.

Take a set of at most \(j-1\) indices of fully restricted insertions.
In the expansion of \(\rho d_i[u]/d_{i-1}\), differentiating the row entries in any subset of these indices uses at most \(j\) insertions into \(p\), with at most one free endpoint.
The column expansion has the same property with the endpoints exchanged.
Multiplication by \(\lambda_i(0)/\lambda_i\) gives (7) for either eligible set of indices.
Of the disjoint sets acting on \(P_i,Q_i\), one is eligible since only one index can carry the exception and a set of size \(j\) leaves the other empty.
This accounts for the entire factor \(\rho|\lambda_i(0)|\).
For example, at a symmetric singleton of multiplicity one with \(X=I_2\) and \(U=\mathbb C^2\), the form \(x^{\mathsf T}Xy-y^{\mathsf T}Xx\) vanishes and has zero derivative in every symmetric direction, yet its derivative in \(e_1e_2^{\mathsf T}\) at \(x=e_1,y=e_2\) is one.
At weight zero the argument requires no bound for that unweighted derivative.
At positive weights, however small, (2) still requires exact vanishing of the weighted derivative for any selected zero-norm form.

### Completion and power traces

The coordinate kernel argument applies to \(X\) and \(X^{\mathsf T}\) since their nullities coincide.
The product of two nonzero minor polynomials in \(u\) gives simultaneous full ranks, with the second factor one for \(s=0\).
If \(k=\dim T\mathcal A\), lifting a quotient basis adds \(s-k\) independent vectors modulo \(\mathcal A\).
The rank hypothesis leaves room for \(k\) further vectors to reach \(r+s\), and the restriction of \(T\) is already onto.
Preimages and a dual basis extension give the free columns and rows, including for unequal multiplicities.
Separate nonzero rescalings preserve invertibility.
Factoring \(S=R'P+QL\) gives the two multipliers modulo \(t^2\), whose linear trace contributions add to \(\operatorname{Tr}(VX)\) after weighting.
This proves (9) at singular test evaluations too.

Transposition preserves the support because the orthogonal projections are real.
Averaging produces exact and residual parts of ranks at most \(2b\), with residual norm at most \(A\varepsilon_o\) on each member.
Conjugating right singular vectors gives the required column convention, and averaging the signed summands preserves the coefficient bounds.
For \(\rho=0\) the corresponding coefficient is zero, and otherwise its modulus is at most \(A\rho\).
The same bounds in (4) for a supported sum follow from the triangle and rank inequalities with the proposed \(2L,2b_0\).

Differentiating (9) at order \(k<N\) costs at most \(k+1\) insertions and one free endpoint.
The same fixed \(u\) occurs on both sides throughout this differentiation.
The estimate (6) applies on that diagonal since it holds uniformly for all allowed directions and probes.
The terms of lower trace order are controlled inductively, and simultaneous evaluation cancels the positive test norm with no lower bound on its size.
Since \(\partial_D^{l-1} X=(l-1)!\,X(DX)^{l-1}\), expanding only the outer \(D\) gives the unnormalized traces of the full sum.
Logarithmic differentiation at zero yields the stated coefficient recurrence, and \(\operatorname{rank}D\le N\) removes all higher degrees.
The empty sum gives determinant one.

For the identity example the simultaneous probe change differentiates every pairing correctly since \(V^{\mathsf T}=V\).
For probes \(z\) of norms at most two, applying the maximum principle to \(t^d p_I(z/(2t))\) at \(t=1/2\) gives the asserted dilation bound even for inhomogeneous forms.
The first coefficient estimate follows on the unit circle.
The two examples then give \(2^n\) at bounded norm and \(1+e^n\) at rank one, verifying the two separate obstructions.

### Compression and the earlier tests

In the changed pencil the completion terms vanish on the retained square because the input projection kills the kernel contribution and the output projection kills the cokernel contribution.
The channel changes preserve the common site exclusion.
Isolating \(h\) axes costs at most \(2h\) in rank and leaves nullity at most \(2h\) by initial invertibility.
For each diagonal block the prefix argument leaves at least its kernel dimension after imposing all earlier equations.
Filling identically on repeated copies therefore costs \(O(h)\) in total.
The inverse difference has the same rank bound and the retained principal submatrix of the triangular inverse still has invertible diagonals in flag order.
For matrix orders \(n_X,n_Z\), the compression gives \(\dim\ker X\le\dim\ker Z+n_X-n_Z=o(n)\).
For a nonempty type list this gives both requirements in (3) eventually.

On a constrained orbit, subtracting the reversed individual term from the weighted joint direction uses the restricted second endpoint on the reversed member and costs at most \(2H\).
The original probe balls remain unchanged.
The common real isometries preserve the transpose constraints and give the claimed determinant identity by splitting off their orthogonal complement.

For the earlier tests the common kernel intersection costs \(O(h)\) dimensions since the number of copies is fixed.
Restricting a bilinear form on both sides loses at most twice that codimension in rank.
The triangular product for a pair has nonzero polynomial factors even when the two forms differ.
For a signed singleton the symmetric contribution in \(y\) has rank \(\operatorname{rank}S-1\) at a nonisotropic \(u\), so rank at least three for \(S\) precludes cancellation by one square.
If \(\operatorname{rank}S\le2\), vanishing of \(K\) on the radical of \(S\) would force \(\operatorname{rank}(S+K)\le2\), contradicting the restriction bound.
This verifies the other case and uses no transpose identity for the diagonal squares.

### Sources and limits

The cited local inputs supply the stated conventions, identities and flag assumptions at the scopes below.
I found no unresolved source use in this implication.
Under the common compression and simultaneous estimates (2), the logarithm of the maximum lies between zero and \(\log C+C\log(AH)\).
This transfers the assumed \(o(n)\) control outside the exceptional sets in the stated mode.
The proof gives no uniform bound for growing \(b\).
The directional estimates for nearly signed arrays and a comparison with the logarithmic potentials remain separate obligations for the Moore–Penrose problem.
This review makes no Task completion finding.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0667_v1.md#statement) | Full implication (1)–(5), fixed ranks, uniform weights and supported sums. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0667_v1.md#argument) | Whole proof including the mixed induction (6)–(7) and all subsequent applications below. |
| [Finding](#finding) | [Free completion](../../claims/Yin_C_F0667_v1.md#test) | Positive norm under (3) and the two-sided identity (8)–(9). |
| [Finding](#finding) | [Power traces](../../claims/Yin_C_F0667_v1.md#powers) | Decomposition, trace induction (10), determinant estimate and both examples. |
| [Finding](#finding) | [Array application](../../claims/Yin_C_F0667_v1.md#arrays) | Nullity, endpoint reversal, compression and conditional bound on the logarithm. |
| [Finding](#finding) | [Original tests](../../claims/Yin_C_F0667_v1.md#original) | Nonvanishing with general invertible diagonal squares after repair. |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Scope of the pseudoinverse question only. |
| [Finding](#finding) | [Spaces and variables](../../claims/Yin_C_F0654_v1.md#statement) | Repeated copies, common probes, transpose and support. |
| [Finding](#finding) | [Derivatives](../../claims/Yin_C_F0650_v1.md#derivatives) | Translation law and commutation for singular or invertible initial matrices. |
| [Finding](#finding) | [Shared probes](../../claims/Yin_C_F0654_v1.md#argument) | Identifications in the induction and norms. |
| [Finding](#finding) | [Rank](../../claims/Yin_C_F0650_v1.md#rank) | Bilinear rank and finite recursion on the minor forms. |
| [Finding](#finding) | [Simultaneous choice](../../claims/Yin_C_F0650_v1.md#argument) | Dimension-independent fraction of all polynomial maxima. |
| [Finding](#finding) | [Pivots](../../claims/Yin_C_F0650_v1.md#pivots) | Vanishing residual, elimination and normalization in the quotient ring. |
| [Finding](#finding) | [Cofactors](../../claims/Yin_C_F0650_v1.md#restriction) | Eligibility of one factor with a restricted endpoint. |
| [Finding](#finding) | [Earlier determinants](../../claims/Yin_C_F0654_v1.md#determinants) | The three tests (6) and their two-sided variation. |
| [Finding](#finding) | [Trace recurrence](../../claims/Yin_C_F0650_v1.md#trace) | Factorials, unnormalized trace and coefficients up to the rank bound. |
| [Finding](#finding) | [Completed pencil](../../claims/Yin_C_F0628_v1.md#statement) | Matrix definitions, repeated flag and excluded axes only. |
| [Finding](#finding) | [Remaining square](../../claims/Yin_C_F0628_v1.md#polynomial) | Vanishing of the compressed completion. |
| [Finding](#finding) | [Probe convention](../../claims/Yin_C_F0655_v1.md#polynomials) | Whole initial balls with shared variables and fixed directions only. |
| [Finding](#finding) | [Triangular reduction](../../claims/Yin_C_F0654_v1.md#nonzero) | Common kernel intersection and flag order for the earlier tests. |
